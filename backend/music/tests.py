from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Album, Artist, FavoriteSong, Playlist, Song


class PlaylistTests(APITestCase):
    def setUp(self):
        user_model = get_user_model()
        self.owner = user_model.objects.create_user(username="owner")
        self.other_user = user_model.objects.create_user(username="listener")
        self.playlist = Playlist.objects.create(name="Focus", owner=self.owner)
        self.client.force_authenticate(user=self.owner)

    def test_list_returns_only_the_signed_in_users_playlists(self):
        Playlist.objects.create(name="Running", owner=self.other_user)

        response = self.client.get(reverse("playlist-list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual([item["id"] for item in response.data], [self.playlist.pk])

    def test_another_user_cannot_delete_the_playlist(self):
        self.client.force_authenticate(user=self.other_user)

        response = self.client.delete(reverse("playlist-detail", args=[self.playlist.pk]))

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertTrue(Playlist.objects.filter(pk=self.playlist.pk).exists())


class FavoriteTests(APITestCase):
    def test_toggle_adds_and_removes_the_same_song(self):
        listener = get_user_model().objects.create_user(username="listener")
        artist = Artist.objects.create(name="Test Artist")
        album = Album.objects.create(title="Test Album", artist=artist)
        song = Song.objects.create(
            title="Test Song", album=album, artist=artist, audio_file="songs/test.mp3"
        )
        self.client.force_authenticate(user=listener)
        url = reverse("song-toggle-favorite", args=[song.pk])
        favorite = FavoriteSong.objects.filter(user=listener, song=song)

        added = self.client.post(url)
        self.assertEqual(added.status_code, status.HTTP_200_OK)
        self.assertIs(added.data["is_favorited"], True)
        self.assertTrue(favorite.exists())

        removed = self.client.post(url)
        self.assertEqual(removed.status_code, status.HTTP_200_OK)
        self.assertIs(removed.data["is_favorited"], False)
        self.assertFalse(favorite.exists())
