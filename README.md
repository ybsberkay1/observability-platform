\# Observability Platformu



Linux ve Windows sunucuların, Docker konteynerlerinin ve örnek bir sipariş uygulamasının metrik, log ve alarmlarla izlendiği platform.



\## Sunucular



| Sunucu | IP adresi | Çalışan bileşenler |

|---|---|---|

| mon-server | 192.168.56.11 | Prometheus, Grafana, Alertmanager, Loki, Blackbox Exporter |

| app-server | 192.168.56.12 | Sipariş uygulaması, Node Exporter, cAdvisor, Alloy |

| win-server | 192.168.56.13 | Windows Exporter, Alloy |



\## Klasör yapısı



```

monitoring/   mon-server'daki izleme servisleri ve Grafana dashboard'ları

app/          app-server'daki sipariş uygulaması ve exporter'lar

windows/      win-server'daki Alloy yapılandırması

docs/         Çözüm kılavuzu

```



\## Kurulum



1\. `.env.example` dosyalarını `.env` adıyla kopyalayıp değerleri doldurun.

2\. Gizli dosyaları oluşturun:

&#x20;  - `monitoring/alertmanager/telegram\_token`

&#x20;  - `monitoring/alertmanager/smtp\_password`

&#x20;  - `monitoring/alertmanager/healthchecks\_url`

&#x20;  - `app/nginx/certs/server.crt` ve `server.key`

3\. mon-server'da `monitoring`, app-server'da `app` klasöründe `sudo docker compose up -d` çalıştırın.

4\. win-server'a Windows Exporter ve Alloy'u kurun, Alloy için `windows/config.alloy` dosyasını kullanın.

5\. Grafana'da `monitoring/grafana/dashboards` klasöründeki dosyaları \*\*Import\*\* ile yükleyin.



\## Çözüm kılavuzu



Alarmların açıklamaları ve çözüm adımları: \[docs/runbooks.md](docs/runbooks.md)

