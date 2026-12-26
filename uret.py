#!/usr/bin/env python3
# Gizlilik sayfalarini uretir: python3 uret.py  (bilardo.html elle yazildi, dokunulmaz)
import html
E = "bsgames999@gmail.com"
OYUN = {
 "kart": dict(ad="Blossom Cards", paket="com.bsgames.cards", tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot;, özel kart desteleri, elmas paketi ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot;, special card decks, a diamond pack and an energy refill. We never see card details. The game only learns whether a product is owned.", video=True),
 "masa": dict(ad="Blossom Table", paket="com.bsgames.tabletop", tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot; ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot; and an energy refill. We never see card details. The game only learns whether a product is owned.", video=False),
 "magnet": dict(ad="Magic Magnets", paket="com.bsgames.magnets", tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot; ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot; and an energy refill. We never see card details. The game only learns whether a product is owned.", video=False),
 "avvadisi": dict(ad="Poof Valley", paket="com.avvadisi.oyun", tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot; ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot; and an energy refill. We never see card details. The game only learns whether a product is owned.", video=False),
 "eslestir": dict(ad="Garage Story", paket="com.bsgames.eslestir", tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot; ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot; and an energy refill. We never see card details. The game only learns whether a product is owned.", video=False),
 "tenekefilo": dict(ad="Scrapyard Aces", paket="com.bsgames.sanayi", tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot; ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot; and an energy refill. We never see card details. The game only learns whether a product is owned.", video=False)
}
CSS = "body{font-family:system-ui,Segoe UI,Roboto,sans-serif;max-width:720px;margin:2rem auto;padding:0 1rem;line-height:1.6;color:#211442;background:#fff2fa}\nh1{color:#805ce0}h2{border-bottom:3px solid #ffcc2e;padding-bottom:.2rem;margin-top:2rem}a{color:#805ce0}"
def sayfa(k, o):
    ad, pk = o["ad"], o["paket"]
    tr_video = "<p>Reklam yüklenemezse kendi oyun tanıtımlarımız oynar. Bu filmler bir dosya sunucumuzdan (Cloudflare) indirilir; indirirken yalnız IP adresin sunucuya görünür, başka bilgi gönderilmez.</p>\n" if o["video"] else "<p>Reklam yüklenemezse telefonun içindeki kendi oyun tanıtımlarımız oynar; bunlar veri göndermez.</p>\n"
    en_video = "<p>If no ad can be loaded, trailers of our own games are played. These films are downloaded from our file server (Cloudflare); while downloading, only your IP address is visible to the server and nothing else is sent.</p>\n" if o["video"] else "<p>If no ad can be loaded, trailers of our own games stored on the phone are played; these send no data.</p>\n"
    return f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>B&amp;S Games: {ad} Gizlilik Politikası / Privacy Policy</title>
<style>{CSS}</style></head><body>
<h1>B&amp;S Games: {ad}</h1>
<p><a href="#tr">Türkçe</a> · <a href="#en">English</a></p>
<h2 id="tr">Türkçe</h2>
<p><strong>Son güncelleme: 26 Aralık 2026. Geliştirici: B&amp;S Games. Oyun: {ad} ({pk})</strong></p>
<p><strong>Bizim topladıklarımız.</strong> Oyun hesap açtırmaz; ad, e-posta, telefon numarası, rehber, fotoğraf ya da kesin konum istemez. İlerlemen, altınların ve ayarların telefonunda saklanır. Oyunu kaldırınca silinir.</p>
<p><strong>Arkadaşlar ve skorlar (isteğe bağlı).</strong> Arkadaş listesi, skor tablosu ya da meydan okuma özelliklerini kullanırsan sunucumuza (Cloudflare) rastgele bir oyuncu kimliği ve oyunun verdiği rastgele bir takma ad (ör. &quot;Neşeli Kedi 42&quot;) kaydedilir. Skorların, arkadaş listen ve davetler de orada tutulur. Gerçek adın, e-postan ya da telefonun alınmaz. Yabancılarla eşleşme, sohbet ve serbest yazı yoktur; yalnız davet koduyla eklediğin arkadaşlar seni görür. Bu verilerin silinmesini istersen {E} adresine yaz.</p>
<p><strong>Reklamlar.</strong> Reklamlar Google AdMob ile gösterilir. Bütün oyunculara çocuk gibi davranırız: reklamlar &quot;çocuklara yönelik&quot; olarak istenir, kişiselleştirilmez ve en fazla G (herkes) derecesindedir. Oyun, telefonun reklam kimliğini okuma iznini kullanmaz. Google reklam göstermek, sıklığını sınırlamak, hileyi önlemek ve hataları bulmak için IP adresi (buradan yaklaşık bölge anlaşılabilir), cihaz ve uygulama bilgileri, reklam etkileşimleri ve hata kayıtlarını işleyebilir. Ayrıntı: <a href="https://policies.google.com/privacy">https://policies.google.com/privacy</a></p>
{tr_video}<p><strong>Satın alma.</strong> {o["tr_satin"]}</p>
<p><strong>Çocuklar.</strong> Çocuklardan bilerek kişisel bilgi toplamayız. Oyunda sohbet ve serbest yazı yoktur. Kumar ve bahis yoktur; oyunlarda gerçek ya da oyun parası yatırılmaz.</p>
<p><strong>Haklarınız ve iletişim.</strong> Sorular ve istekler için: {E}. Politika değişirse bu sayfada yayınlanır.</p>
<h2 id="sil">Veri silme</h2>
<p>Sunucuda yalnız rastgele oyuncu kimliğin, takma adın, skorların ve arkadaş listen tutulur. Silinmesini istemek için {E} adresine oyunun adını ve Arkadaşlar sayfasında görünen takma adını yaz; en geç 30 gün içinde bu verileri sileriz. Telefondaki ilerleme, oyunu kaldırınca silinir. Sunucu verisi silinince arkadaş listen ve skorların da silinir.</p>
<h2 id="en">English</h2>
<p><strong>Last updated: 26 December 2026. Developer: B&amp;S Games. Game: {ad} ({pk})</strong></p>
<p><strong>What we collect.</strong> The game has no accounts and does not ask for your name, e-mail, phone number, contacts, photos or precise location. Progress, gold and settings are stored on your phone and are deleted when you remove the game.</p>
<p><strong>Friends and scores (optional).</strong> If you use the friends list, leaderboard or challenge features, a random player ID and a random nickname given by the game (e.g. &quot;Happy Cat 42&quot;) are stored on our server (Cloudflare). Your scores, friend list and invitations are kept there too. Your real name, e-mail or phone are not collected. There is no matching with strangers, no chat and no free text; only friends you add with an invite code can see you. To have this data deleted, write to {E}.</p>
<p><strong>Ads.</strong> Ads are shown with Google AdMob. We treat every player as a child: ads are requested as child-directed, are not personalised and are rated G at most. The game does not use the permission to read the phone&#x27;s advertising ID. To show ads, limit how often they appear, prevent fraud and find errors, Google may process the IP address (which can indicate an approximate area), device and app information, ad interactions and diagnostics. Details: <a href="https://policies.google.com/privacy">https://policies.google.com/privacy</a></p>
{en_video}<p><strong>Purchases.</strong> {o["en_satin"]}</p>
<p><strong>Children.</strong> We do not knowingly collect personal information from children. There is no chat or free text in the game. There is no gambling or betting; no real or in-game money is staked in matches.</p>
<p><strong>Your rights and contact.</strong> Questions and requests: {E}. Changes to this policy will be published on this page.</p>
<h2 id="sil-en">Data deletion</h2>
<p>The server keeps only your random player ID, nickname, scores and friend list. To request deletion, write to {E} with the game name and the nickname shown on the Friends page; we delete this data within 30 days. Progress on your phone is deleted when you remove the game. When server data is deleted, your friend list and scores are deleted too.</p>
</body></html>
"""
for k, o in OYUN.items():
    open(f"{k}.html", "w", encoding="utf-8").write(sayfa(k, o).replace("{E}", E))
open("index.html", "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>B&amp;S Games: Gizlilik / Privacy</title><style>{CSS}</style></head><body><h1>B&amp;S Games</h1><p>Gizlilik Politikaları / Privacy Policies</p><ul><li><a href="bilardo.html">Blossom Break</a></li><li><a href="kart.html">Blossom Cards</a></li><li><a href="masa.html">Blossom Table</a></li></ul></body></html>
""")
