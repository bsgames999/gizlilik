#!/usr/bin/env python3
# Gizlilik sayfalarini uretir: python3 uret.py  (7 oyunun hepsi buradan; HTML'leri elle degistirme)
import html
E = "bsgames999@gmail.com"
OYUN = {
 "bilardo": dict(ad="Blossom Break", paket="com.bilardo3d.oyun", tr_satin="Google Play ile alınan ürün: &quot;Reklamsız&quot;. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Product bought through Google Play: &quot;No ads&quot;. We never see card details. The game only learns whether the product is owned.", video=True),
 "kart": dict(ad="Blossom Cards", paket="com.bsgames.cards", tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot;, özel kart desteleri, elmas paketi ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot;, special card decks, a diamond pack and an energy refill. We never see card details. The game only learns whether a product is owned.", video=True),
 "masa": dict(ad="Blossom Table", paket="com.bsgames.tabletop", tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot; ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot; and an energy refill. We never see card details. The game only learns whether a product is owned.", video=True),
 "magnet": dict(ad="Magic Magnets", paket="com.bsgames.magnets", tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot; ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot; and an energy refill. We never see card details. The game only learns whether a product is owned.", video=True),
 "avvadisi": dict(ad="Poof Valley", paket="com.avvadisi.oyun", acik=True, tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot; ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot; and an energy refill. We never see card details. The game only learns whether a product is owned.", video=True),
 "eslestir": dict(ad="Garage Story", paket="com.bsgames.eslestir", tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot; ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot; and an energy refill. We never see card details. The game only learns whether a product is owned.", video=True),
 "tenekefilo": dict(ad="Scrapyard Aces", paket="com.bsgames.sanayi", tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot; ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot; and an energy refill. We never see card details. The game only learns whether a product is owned.", video=True),
 "mevzi": dict(ad="Goblin Ridge", paket="com.bsgames.goblinridge", acik=True, tr_satin="Google Play ile alınan ürünler: &quot;Reklamsız&quot; ve enerji dolumu. Kart bilgilerini biz görmeyiz. Oyun yalnız ürünün alınıp alınmadığını öğrenir.",
   en_satin="Products bought through Google Play: &quot;No ads&quot; and an energy refill. We never see card details. The game only learns whether a product is owned.", video=True)
}
CSS = "body{font-family:system-ui,Segoe UI,Roboto,sans-serif;max-width:720px;margin:2rem auto;padding:0 1rem;line-height:1.6;color:#211442;background:#fff2fa}\nh1{color:#805ce0}h2{border-bottom:3px solid #ffcc2e;padding-bottom:.2rem;margin-top:2rem}a{color:#805ce0}"
def sayfa(k, o):
    ad, pk = o["ad"], o["paket"]
    tr_video = "<p>Reklam yüklenemezse kendi oyun tanıtımlarımız oynar. Bu filmler Wi-Fi varken (ya da sen izin verince) bir dosya sunucumuzdan (Cloudflare) indirilir ve ayarlardan silinebilir; indirirken yalnız IP adresin sunucuya görünür, başka bilgi gönderilmez.</p>\n" if o["video"] else "<p>Reklam yüklenemezse telefonun içindeki kendi oyun tanıtımlarımız oynar; bunlar veri göndermez.</p>\n"
    en_video = "<p>If no ad can be loaded, trailers of our own games are played. These films are downloaded from our file server (Cloudflare) on Wi-Fi (or when you allow it) and can be deleted in the settings; while downloading, only your IP address is visible to the server and nothing else is sent.</p>\n" if o["video"] else "<p>If no ad can be loaded, trailers of our own games stored on the phone are played; these send no data.</p>\n"
    if k in ("magnet", "eslestir"):
        tr_giris = "Hiçbir özellik için giriş gerekmez. Önce doğum yılı sorulur; 14 yaşından küçüklere Google girişi gösterilmez. Doğum yılı yalnız telefonda durur, bize gönderilmez."
        en_giris = "No feature requires signing in. The birth year is asked first; Google sign-in is not shown to players under 14. The birth year stays on the phone and is not sent to us."
    else:
        tr_giris = "Oyunu oynamak için giriş gerekmez. Arkadaşlarla birlikte oynamak ve satın alma yapmak için Google hesabıyla giriş istenir."
        en_giris = "Signing in is not needed to play. Playing with friends and making purchases require signing in with a Google account."
    tr_ark = "yalnız davet koduyla eklediğin arkadaşlar takma adını ve skorlarını görür."; en_ark = "only friends you add with an invite code see your nickname and scores."
    if o.get("acik"):
        tr_ark = "Bu oyunda <strong>skor tabloları bütün oyunculara açıktır</strong>: sunucunun verdiği kullanıcı adın (ör. guesta00001) ve puanın orada görünür, başka hiçbir bilgin görünmez. Arkadaşlarla karşılıklı oyun yoktur, yalnız skorlar karşılaştırılır. Kaydını &quot;Hesabımı sil&quot; ile kaldırabilirsin."
        en_ark = "In this game the <strong>leaderboards are visible to all players</strong>: the username given by our server (e.g. guesta00001) and your score appear there and nothing else. There is no head-to-head play with friends, only scores are compared. You can remove your record with &quot;Delete my account&quot;."
    return f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>B&amp;S Games: {ad} Gizlilik Politikası / Privacy Policy</title>
<style>{CSS}</style></head><body>
<h1>B&amp;S Games: {ad}</h1>
<p><a href="#tr">Türkçe</a> · <a href="#en">English</a></p>
<h2 id="tr">Türkçe</h2>
<p><strong>Son güncelleme: 27 Aralık 2026. Geliştirici: B&amp;S Games. Oyun: {ad} ({pk})</strong></p>
<p><strong>Bizim topladıklarımız.</strong> Oyunu hesap açmadan, misafir olarak oynayabilirsin. Telefon numarası, rehber, fotoğraf ya da kesin konum istemeyiz. İlerlemen, altınların ve ayarların telefonunda saklanır; oyunu kaldırınca silinir.</p>
<p><strong>Misafir oyuncu.</strong> İnternet varken oyun, sunucumuzdan (Cloudflare) rastgele bir oyuncu kimliği ve rastgele bir takma ad (ör. &quot;Neşeli Kedi 42&quot;) alabilir. Bununla skorların tutulur ve oynayanlar arasında kaçıncı olduğun gösterilir. Bu kayıt gerçek kimliğine bağlı değildir.</p>
<p><strong>Google ile giriş (isteğe bağlı).</strong> {tr_giris} Giriş yaparken Google bize hesap numaranı, adını ve e-posta adresini içeren bir doğrulama belgesi verir. Biz hesap numaranı yalnız özet (hash) olarak saklarız; adını ve e-postanı saklamayız. Aynı hesapla girdiğin bütün B&amp;S oyunlarında arkadaşların ortaktır.</p>
<p><strong>Arkadaşlar ve birlikte oyun.</strong> Arkadaş listen, davetlerin, kurduğun oyun odaları, odadaki hamleler ve sana verilen haklar sunucumuzda tutulur. Yabancılarla eşleşme, sohbet ve serbest yazı yoktur; {tr_ark}</p>
<p><strong>Test sürümleri.</strong> Test sürümlerinde &quot;Rapor&quot; düğmesine basarsan ekran görüntüsü, telefon modeli, Android sürümü ve oyun kayıtları bize gelir. Bunlar yalnız hata bulmak içindir.</p>
<p><strong>Reklamlar.</strong> Reklamlar Google AdMob ile gösterilir. Bütün oyunculara çocuk gibi davranırız: reklamlar &quot;çocuklara yönelik&quot; olarak istenir, kişiselleştirilmez ve en fazla G (herkes) derecesindedir. Oyun, telefonun reklam kimliğini okuma iznini kullanmaz. Google reklam göstermek, sıklığını sınırlamak, hileyi önlemek ve hataları bulmak için IP adresi (buradan yaklaşık bölge anlaşılabilir), cihaz ve uygulama bilgileri, reklam etkileşimleri ve hata kayıtlarını işleyebilir. Ayrıntı: <a href="https://policies.google.com/privacy">https://policies.google.com/privacy</a></p>
{tr_video}<p><strong>Satın alma.</strong> {o["tr_satin"]}</p>
<p><strong>Çocuklar.</strong> Çocuklardan bilerek kişisel bilgi toplamayız. Oyunda sohbet ve serbest yazı yoktur. Kumar ve bahis yoktur; oyunlarda gerçek ya da oyun parası yatırılmaz.</p>
<p><strong>Haklarınız ve iletişim.</strong> Sorular ve istekler için: {E}. Politika değişirse bu sayfada yayınlanır.</p>
<h2 id="sil">Veri silme</h2>
<p><strong>Oyunun içinden:</strong> Arkadaşlar sayfasında &quot;Hesabımı sil&quot; düğmesine bas (misafirsen de olur). Hesap bağın, takma adın, skorların, arkadaş listen ve hakların sunucudan hemen silinir.</p>
<p><strong>Oyun telefonunda yoksa:</strong> {E} adresine oyunun adını ve Arkadaşlar sayfasında görünen takma adını yaz; en geç 30 gün içinde sileriz. Telefondaki ilerleme, oyunu kaldırınca silinir. Google Play'deki satın alma kayıtlarını Google tutar.</p>
<h2 id="en">English</h2>
<p><strong>Last updated: 27 December 2026. Developer: B&amp;S Games. Game: {ad} ({pk})</strong></p>
<p><strong>What we collect.</strong> You can play as a guest without an account. We do not ask for your phone number, contacts, photos or precise location. Progress, gold and settings are stored on your phone and are deleted when you remove the game.</p>
<p><strong>Guest players.</strong> When online, the game may get a random player ID and a random nickname (e.g. &quot;Happy Cat 42&quot;) from our server (Cloudflare). It is used to keep your scores and to show your rank among players. This record is not linked to your real identity.</p>
<p><strong>Google sign-in (optional).</strong> {en_giris} When you sign in, Google gives us a verification token containing your account number, name and e-mail address. We store the account number only as a hash; we do not store your name or e-mail. Your friends are shared across all B&amp;S games you sign in to with the same account.</p>
<p><strong>Friends and playing together.</strong> Your friend list, invitations, game rooms, the moves made in them and any perks given to you are kept on our server. There is no matching with strangers, no chat and no free text; {en_ark}</p>
<p><strong>Test versions.</strong> If you press the &quot;Report&quot; button in a test version, a screenshot, the phone model, the Android version and game logs are sent to us. They are used only to find bugs.</p>
<p><strong>Ads.</strong> Ads are shown with Google AdMob. We treat every player as a child: ads are requested as child-directed, are not personalised and are rated G at most. The game does not use the permission to read the phone&#x27;s advertising ID. To show ads, limit how often they appear, prevent fraud and find errors, Google may process the IP address (which can indicate an approximate area), device and app information, ad interactions and diagnostics. Details: <a href="https://policies.google.com/privacy">https://policies.google.com/privacy</a></p>
{en_video}<p><strong>Purchases.</strong> {o["en_satin"]}</p>
<p><strong>Children.</strong> We do not knowingly collect personal information from children. There is no chat or free text in the game. There is no gambling or betting; no real or in-game money is staked in matches.</p>
<p><strong>Your rights and contact.</strong> Questions and requests: {E}. Changes to this policy will be published on this page.</p>
<h2 id="sil-en">Data deletion</h2>
<p><strong>Inside the game:</strong> press &quot;Delete my account&quot; on the Friends page (guests can do this too). Your account link, nickname, scores, friend list and perks are deleted from the server immediately.</p>
<p><strong>Without the game installed:</strong> write to {E} with the game name and the nickname shown on the Friends page; we delete the data within 30 days. Progress on your phone is deleted when you remove the game. Google keeps its own Google Play purchase records.</p>
</body></html>
"""
for k, o in OYUN.items():
    open(f"{k}.html", "w", encoding="utf-8").write(sayfa(k, o).replace("{E}", E))
open("index.html", "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>B&amp;S Games: Gizlilik / Privacy</title><style>{CSS}</style></head><body><h1>B&amp;S Games</h1><p>Gizlilik Politikaları / Privacy Policies</p><ul>{''.join(f'<li><a href="{k}.html">{o["ad"]}</a></li>' for k, o in OYUN.items())}</ul></body></html>
""")
