\# Çözüm Kılavuzu



Her başlık bir alarmı açıklar. Telegram mesajındaki "Kılavuzu aç" bağlantısı ilgili başlığı açar.



\## SunucuAyaktaMı

\*\*Anlamı:\*\* Sunucu ping'e yanıt vermiyor.

\*\*Yapılacaklar:\*\* VirtualBox'ta sunucunun açık olduğunu kontrol et. Açıksa Host-Only ağ ayarlarına bak.



\## SunucuCPUKullanımı

\*\*Anlamı:\*\* CPU kullanımı 5 dakikadır %90 ve üzerinde.

\*\*Yapılacaklar:\*\* Linux'ta \[Infra] Konteyner dashboard'undan, Windows'ta Görev Yöneticisi'nden en çok CPU kullananı bul.



\## SunucuRAMKullanımı

\*\*Anlamı:\*\* RAM kullanımı 5 dakikadır %90 ve üzerinde.

\*\*Yapılacaklar:\*\* Linux'ta \[Infra] Konteyner dashboard'undan, Windows'ta Görev Yöneticisi'nden en çok RAM kullananı bul.



\## SunucuDiskDoluluğu

\*\*Anlamı:\*\* Disk doluluğu %90 ve üzerinde.

\*\*Yapılacaklar:\*\* Gereksiz dosyaları sil. Linux'ta kullanılmayan imajları `sudo docker image prune` ile temizle.



\## SunucuSaatSenkronizasyonu

\*\*Anlamı:\*\* Saat eşitleme servisi çalışmıyor.

\*\*Yapılacaklar:\*\* Linux'ta `sudo systemctl start chrony`, Windows'ta `Start-Service w32time` çalıştır.



\## KonteynerAyaktaMı

\*\*Anlamı:\*\* Konteyner 60 saniyedir çalışmıyor.

\*\*Yapılacaklar:\*\* İlgili klasörde `sudo docker compose up -d` çalıştır.



\## KonteynerCPUKullanımı

\*\*Anlamı:\*\* Konteyner sunucu CPU'sunun %90'ından fazlasını kullanıyor.

\*\*Yapılacaklar:\*\* Konteynerin loglarına bak, gerekirse `sudo docker compose restart <servis>` ile yeniden başlat.



\## KonteynerRAMKullanımı

\*\*Anlamı:\*\* Konteyner RAM sınırının %90'ından fazlasını kullanıyor.

\*\*Yapılacaklar:\*\* Konteyneri yeniden başlat ya da compose.yml'deki `mem\_limit` değerini artır.



\## KonteynerYenidenBaşlamaSayısı

\*\*Anlamı:\*\* Konteyner 5 dakikada 3 ve daha fazla kez yeniden başladı.

\*\*Yapılacaklar:\*\* `sudo docker compose logs --tail 50 <servis>` ile hatanın nedenini bul.



\## UygulamaBileşenleriAyaktaMı

\*\*Anlamı:\*\* Nginx, API, PostgreSQL, Redis veya Worker çalışmıyor.

\*\*Yapılacaklar:\*\* app-server'da `/observability-platform/app` klasöründe `sudo docker compose up -d` çalıştır. API yeniden oluştuysa Nginx'i de yeniden başlat.



\## UygulamaHatalıYanıtOranı5xx

\*\*Anlamı:\*\* Son 5 dakikada isteklerin %10'undan fazlası hata (5xx) ile yanıtlandı.

\*\*Yapılacaklar:\*\* Grafana Explore'da `{host="app-server", service="api"} |= "500"` sorgusuyla hata veren adresi bul.



\## UygulamaYanıtSüresi

\*\*Anlamı:\*\* Son 5 dakikada ortalama yanıt süresi 0,9 saniye ve üzerinde.

\*\*Yapılacaklar:\*\* \[Infra] Konteyner dashboard'unda API'nin CPU ve RAM kullanımına bak.



\## KuyruktaBekleyenSiparişSayısı

\*\*Anlamı:\*\* Kuyrukta 90 ve üzeri sipariş bekliyor.

\*\*Yapılacaklar:\*\* Worker'ın çalıştığını `sudo docker compose ps worker` ile kontrol et, loglarına bak.



\## PlatformBileşenleriAyaktaMı

\*\*Anlamı:\*\* İzleme sisteminin bir bileşeni çalışmıyor.

\*\*Yapılacaklar:\*\* Mesajdaki sunucuda bileşenin durumuna bak, durmuşsa başlat. win-server'da Hizmetler ekranını kullan.



\## ServisErişilebilirMi

\*\*Anlamı:\*\* Bir servise dışarıdan erişilemiyor.

\*\*Yapılacaklar:\*\* \[Platform] Sistem Durumu dashboard'undan hangi servis olduğunu bul, çalıştığını kontrol et.



\## SiparişUygulamasıSSLSertifikasıKalanGün

\*\*Anlamı:\*\* Sertifikanın bitmesine 14 günden az kaldı.

\*\*Yapılacaklar:\*\* Yeni sertifika oluştur, `nginx/certs` klasörüne koy ve Nginx'i yeniden başlat.



\## Watchdog

\*\*Anlamı:\*\* Alarm sisteminin çalıştığını gösteren sinyal. Her zaman açıktır.

\*\*Yapılacaklar:\*\* healthchecks.io'dan "DOWN" bildirimi gelirse mon-server'da Prometheus ve Alertmanager'ın çalıştığını kontrol et.

