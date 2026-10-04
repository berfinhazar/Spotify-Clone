# 🎵 Spotify Benzeri Müzik Uygulaması

Django REST Framework (backend) + React (frontend) ile geliştirilmiş bir müzik streaming uygulaması.

## 🌐 Canlı Uygulama

🎧 **Vibefy:** https://spotify-clone-eight-psi-84.vercel.app

## Özellikler
- Kullanıcı kayıt/giriş sistemi (JWT tabanlı authentication)
- Şarkı, albüm, sanatçı listeleme
- Arama fonksiyonu
- Çalma listesi (playlist) oluşturma / şarkı ekleme-çıkarma
- Müzik çalar: oynat/duraklat, ses seviyesi, ilerleme çubuğu, sıradaki/önceki şarkı
- Beğenilen şarkılar (favoriler)
- Responsive tasarım (Tailwind CSS)

## Teknolojiler
- **Backend:** Django 6, Django REST Framework, Simple JWT, django-cors-headers, SQLite
- **Frontend:** React 19, Vite, React Router, Axios, Tailwind CSS 4

---

## Kurulum ve Çalıştırma

### Yöntem 1: Docker ile (önerilen)

Proje kök dizininde:

```bash
docker compose up --build
```

Yerel veritabanına migration uygulamak için `docker compose exec backend python manage.py migrate` çalıştır.

Servislerin durumunu proje kökünde `docker compose ps` ile kontrol edebilirsin.

- Backend: http://localhost:8000
- Frontend: http://localhost:3000
- Admin panel: http://localhost:8000/admin (admin / admin12345)

Bir servis açılmazsa `docker compose logs backend` veya `docker compose logs frontend` ile ilgili çıktıyı incele.

Geliştirme oturumu bittikten sonra proje kökünde `docker compose down` ile servisleri durdur.

### Yöntem 2: Manuel (Docker'sız)

**Backend:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser  # yönetim paneline erişim gerekiyorsa
python manage.py seed_data    # örnek veri ekler (opsiyonel)
python manage.py runserver
```

**Frontend (ayrı bir terminalde):**
```bash
cd frontend
npm install
npm run dev
```

Manuel kurulumda frontend için `npm run dev` çıktısındaki adresi kullan. Frontend varsayılan olarak backend'e `http://localhost:8000/api` üzerinden bağlanır.

---

Üretim derlemesini yerelde kontrol etmek için `frontend` klasöründe `npm run build`, ardından `npm run preview` çalıştır. Önizleme adresini terminal çıktısından aç.

### Frontend ve API bağlantısı

Vercel dağıtımında frontend proje dizini olarak `frontend` klasörünü seç. Buradaki `vercel.json`, uygulama içindeki bir adres doğrudan açıldığında isteği `index.html` dosyasına yönlendirir.

Frontend farklı bir adrese dağıtılıyorsa Vercel'de `VITE_API_URL` değerini backend'in `/api` ile biten adresine ayarla ve frontend'i yeniden dağıt. Django tarafında `CORS_ALLOWED_ORIGINS` listesine frontend'in tam origin'ini (protokol ve alan adı) ekle. `ALLOWED_HOSTS` için backend sunucusunun alan adını protokol olmadan yaz.

## Proje Yapısı

```
Spotify-Clone/
│
├── backend/
│   ├── accounts/
│   │   ├── migrations/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── views.py
│   │
│   ├── core/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── music/
│   │   ├── management/
│   │   │   └── commands/
│   │   │       └── seed_data.py
│   │   ├── migrations/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── views.py
│   │
│   ├── manage.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── public/
│   │   ├── favicon.svg
│   │   └── icons.svg
│   │
│   ├── src/
│   │   ├── api/
│   │   │   └── axios.js
│   │   │
│   │   ├── assets/
│   │   │   └── hero.png
│   │   │
│   │   ├── components/
│   │   │   ├── AddToPlaylistMenu.jsx
│   │   │   ├── Navbar.jsx
│   │   │   ├── PlayerBar.jsx
│   │   │   └── SongRow.jsx
│   │   │
│   │   ├── context/
│   │   │   ├── AuthContext.jsx
│   │   │   └── PlayerContext.jsx
│   │   │
│   │   ├── pages/
│   │   │   ├── Favorites.jsx
│   │   │   ├── Home.jsx
│   │   │   ├── Login.jsx
│   │   │   ├── Playlists.jsx
│   │   │   ├── Register.jsx
│   │   │   └── Search.jsx
│   │   │
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   ├── vite.config.js
│   └── Dockerfile
│
├── docker-compose.yml
├── package.json
├── package-lock.json
├── .gitignore
└── README.md
```

## API Uç Noktaları (Endpoints)

| Method | URL | Açıklama |
|---|---|---|
| POST | `/api/auth/register/` | Kayıt ol |
| POST | `/api/auth/login/` | Giriş yap (access + refresh token döner) |
| POST | `/api/auth/login/refresh/` | Erişim belirtecini yenile (body: `{"refresh": "<refresh_token>"}`) |
| GET | `/api/auth/me/` | Giriş yapmış kullanıcı bilgisi |
| GET | `/api/artists/` | Sanatçıları listele. Ada göre aramak için `?search=` kullan. |
| GET | `/api/albums/` | Albümleri listele. Albüm veya sanatçı adına göre aramak için `?search=` kullan. |
| GET | `/api/songs/?search=xyz` | Şarkıları listele veya şarkı, albüm ve sanatçı adına göre ara |
| POST | `/api/songs/{id}/toggle_favorite/` | Favorilere ekle veya çıkar. Yanıt güncel durumu `is_favorited` alanında döndürür. |
| GET/POST | `/api/playlists/` | Çalma listelerini listele / oluştur |
| POST | `/api/playlists/{id}/add_song/` | Playliste şarkı ekle (body: `{"song_id": 3}`) |
| POST | `/api/playlists/{id}/remove_song/` | Çalma listesinden şarkı çıkar (body: `{"song_id": 3}`) |
| GET | `/api/favorites/` | Oturumdaki kullanıcının favori şarkılarını listele |

Çalma listesi uç noktaları oturumdaki kullanıcının kendi listelerini döndürür.

Kimlik doğrulaması isteyen isteklere giriş yanıtındaki erişim belirtecini `Authorization: Bearer <access_token>` başlığıyla ekle. Süresi dolduğunda tablodaki yenileme uç noktasını kullan.

Giriş akışını kontrol etmek için `GET /api/auth/me/` isteğini erişim belirteciyle gönder ve yanıtın oturum açtığın kullanıcıya ait olduğunu doğrula.

### API bağlantısını doğrulama

Backend çalışırken tarayıcıdan `http://localhost:8000/api/songs/` adresini açıp JSON yanıtını kontrol et. Frontend'den yapılan istek başarısız olursa tarayıcının Network sekmesinde istek adresini ve HTTP durum kodunu kontrol et.

Dağıtımdan sonra test hesabıyla giriş yapıp bir çalma listesi oluştur ve listeye bir şarkı ekle. Sayfayı yenilediğinde şarkının listede kaldığını doğrula.

## Gerçek Müzik Dosyaları Ekleme

Seed komutu (`seed_data`) demo amaçlı boş placeholder mp3 dosyaları oluşturur (player arayüzünü
test etmek için). Bir demo parçası oynatılmıyorsa yönetim panelinden ilgili kaydın `Audio file` alanını kontrol et. Gerçek ses dosyaları eklemek için:

1. `/admin` paneline gir (admin / admin12345)
2. Music > Songs bölümünden şarkıları düzenle, "Audio file" alanına gerçek bir .mp3 dosyası yükle
3. Ya da kendi seed script'ini yazıp gerçek dosya yollarını kullan

## Notlar

- Üretim ortamında `SECRET_KEY` için ayrı bir gizli değer tanımla, `DEBUG=False` kullan ve `ALLOWED_HOSTS` listesine backend'in alan adını ekle.
- Veritabanı SQLite olarak ayarlandı (hızlı kurulum için). PostgreSQL'e geçmek istersen
  `core/settings.py` içindeki `DATABASES` bölümünü güncellemen yeterli.
