# Nida — Privacy Policy

This document describes how the **Nida** mobile application (“**App**”) and related **public remote content** hosted in this repository may handle information. It is provided for transparency and for **App Store** / **Google Play** disclosure requirements.

**Privacy Policy URL (App Store / other stores):**  
`https://github.com/ismile94/nidaunnur-content/blob/main/PRIVACY.md`

**Languages:** English, Turkish, Arabic, Portuguese, Spanish, German, Dutch, Kurdish (Kurmanji), Kurdish (Sorani) — the substantive sections below repeat the same policy in each language.

**Controller / contact:** Ismail Aram — **ismailaram94@gmail.com** · **support@nidaadhan.com**

**Last updated:** 29 December 2026

---

## Data deletion — how to request deletion of your data

**There is a data deletion process.** You may request deletion of your personal data at any time. You can also delete your account yourself in the app: [how to delete your account](https://www.nidaadhan.com/delete-account).

**How to submit a request**

1. Send an email to **ismailaram94@gmail.com** or **support@nidaadhan.com**.
2. Use the subject line: **Data deletion request**.
3. Include the email address of your optional Nida account (if you created one) and whether you use Google Play or the App Store.

**What we delete**

- Your optional Nida account (email sign-in)
- Cloud-synced app preferences linked to that account
- Forum profile data and related community data we control
- Support messages that we still hold

**On-device data**

Settings, caches, and downloads stored only on your phone are removed when you **clear the app’s data** in Android/iOS settings or **uninstall** the App. If you never created an account, this is sufficient: we do not keep a personal account for you on our servers.

**Timeline**

We complete verifiable deletion requests within **30 days**.

---

## English

### 1. Scope

This policy applies to the Nida App (iOS, Android, and similar builds) and to **public** configuration and media files served from the repository **ismile94/nidaunnur-content** (for example via **jsDelivr** and **raw.githubusercontent.com**). It does **not** apply to third-party websites you open through in-app links (those sites have their own policies).

### 2. Accounts

A Nida account is **optional**. Core features (prayer times, Quran, Qibla, dhikr, reminders) work **without** signing in. If you choose to create an account (email and password, Google sign-in, or Sign in with Apple on iPhone), it is used for optional **cloud sync** of preferences and for the **community forum**.

### 3. Categories of data and purposes

Depending on your choices and device permissions, the App may process:

- **Location (approximate or precise):** To compute **prayer times** for your place, show **Qibla** direction, load **map** views, suggest **nearby places of worship**, and related time-zone or routing helpers. Location-related requests may be sent to **prayer-calculation APIs** (including **Aladhan** calendar endpoints with coordinates), **Google Maps Platform** services (Maps, Places, Directions, Time Zone API as used by the App), or other network services the App calls for these features. If you deny location access, you may still be able to use **manual city / coordinate** entry where the App supports it.

- **Locally stored preferences:** The App may store settings (for example language, prayer preferences, notification toggles, cached prayer times) on your device using mechanisms such as **local storage / SharedPreferences**. This data stays on the device unless a feature explicitly sends it to a server.

- **Notifications:** Where you enable them, the App may schedule **local notifications** on your device. Content needed for those notifications is processed on-device or prepared locally; we do not operate a generic “push notification account” for advertising in the App’s core design described here. Newer versions can also receive occasional **announcements** from us (for example about the App or prayer times). For this the App subscribes your device to a channel for your app language in **Firebase Cloud Messaging** (Google), which uses an identifier of the app installation. No account is needed, we do not keep a list of devices for it, and you can turn it off in the App under Settings → “Announcements from Nida”.

- **Usage analytics (aggregated):** The App may use **Firebase Analytics** (Google) to collect **aggregated** usage and diagnostic signals to understand feature usage and stability. This is intended to avoid collecting unnecessary personally identifying details; however, analytics providers may receive technical identifiers typical of mobile analytics (such as device/app instance identifiers) according to their own infrastructure.

- **Our own usage statistics:** Once a day, when you open the App, it sends a short record to our own database, hosted by **Supabase**: the app language, the country of your main city, the operating system and the app build number, with a random number created only for this purpose. We use it to see how many people use the App in each language. The number is not linked to your account, name, email or push address, and your city and location are not included. Daily records are deleted after 90 days, and the record of an installation that has not been opened for one year is deleted. After that we keep only totals, without the number.

- **Profile answers in statistics:** If you answer the questions about your age range, your gender and whether you came to Islam later in life, these answers are used in statistics. They are sent, without your name or email, to our own statistics and to Firebase Analytics. The App does not ask separately before sending them. Answering is optional, and every feature works without it. They are not sent if you are under 18 or have not given your age range. The month and year you came to Islam are not sent. You can change an answer at any time; the new answer replaces the old one in our statistics. Some earlier versions of the App have a “Use my answers in statistics” setting and send these answers only while it is on. Newer versions do not have this setting: after you update the App to one of them, answers you have already given are sent even if it was off. Versions older than those sent these answers, including the month and year, to Firebase Analytics.

- **Fonts and media:** The App may download **fonts** (for example via **Google Fonts** packaging used in the project) or **audio / images** from configured hosts. Remote **seasonal content** and translations may be loaded from **GitHub / CDN** endpoints pointing at **nidaunnur-content** or similar public URLs.

- **Diagnostics you choose to send:** If you use a “report problem” or support flow, any information you include in that message (including contact details you type) is handled for **support** purposes.

### 4. Legal bases (where GDPR-style concepts apply)

We rely on **performance of the service you request** (prayer times, maps, reminders), **your consent** (permissions such as location or notifications), and **legitimate interests** (security, fraud prevention, product improvement through aggregated analytics), as applicable under local law.

### 5. Sharing and processors

We do not sell your personal information. The App may transmit data to **service providers / infrastructure** needed to operate features, including but not limited to:

- **Google** (Firebase Analytics, Maps Platform, fonts or other Google-hosted assets as configured),
- **Supabase** (optional account, cloud sync, forum and our own usage statistics),
- **Aladhan** (or successor endpoints) for prayer-time calculations,
- **GitHub / jsDelivr** (public content delivery),
- **Apple** / **Google** as platform vendors for distribution, crash/diagnostic tooling they provide on-device, and their applicable store policies.

Those providers process data under their own terms and privacy policies.

### 6. Retention

- **On-device** preferences and caches persist until you clear app data / uninstall or the App overwrites them.
- **Our usage statistics:** daily records 90 days; an installation’s record until one year after it was last opened, or until you delete your account in the app.
- **Server-side** retention (if any) for analytics or APIs depends on each provider’s policies.

### 7. Your choices

You can **withdraw permissions** in your device settings (location, notifications, etc.), use **manual location** where supported, **limit ad tracking / analytics** options the platform offers, or **uninstall** the App.

### 7.1 Data deletion

To request deletion of your personal data, email **ismailaram94@gmail.com** or **support@nidaadhan.com** with the subject **Data deletion request** and the email of your Nida account (if any). We delete the account, cloud-synced settings, forum profile data we control, and support messages we still hold, within **30 days**. On-device data is removed by clearing app data or uninstalling. See the **Data deletion** section at the top of this page for the full process.

### 8. Children

The App is not directed at children to collect data from them beyond what is reasonably needed to provide general utility features. Parents or guardians should supervise device permissions.

### 9. International transfers

Providers may process data in countries other than your own. We rely on standard contractual mechanisms / provider safeguards where required.

### 10. Changes

We may update this policy. The “Last updated” date will change; material changes may also be reflected in store listings or in-app notices where appropriate.

### 11. Contact

Questions, access requests, or **data deletion requests**: **ismailaram94@gmail.com** or **support@nidaadhan.com**. For deletion, follow the **Data deletion** section at the top of this page.

---

## Türkçe

### 1. Kapsam

Bu metin **Nida** mobil uygulaması (“**Uygulama**”) ile bu depoda barındırılan **herkese açık uzaktan içerik** dosyalarının (ör. **jsDelivr** ve **raw.githubusercontent.com** üzerinden sunulan) veri işleme açıklamasını içerir. Uygulama içinden açtığınız **üçüncü taraf web siteleri** bu metnin dışındadır.

### 2. Hesaplar

Nida hesabı **isteğe bağlıdır**. Namaz vakitleri, Kur’an, kıble ve diğer temel özellikler **giriş yapmadan** çalışır. Hesap oluşturursanız (e-posta ve şifre, Google ya da iPhone’da Apple ile), isteğe bağlı **bulut senkronizasyonu** ve **topluluk forumu** için kullanılır.

### 3. Veri türleri ve amaçlar

İzinlerinize ve kullanımınıza bağlı olarak işlenebilecekler:

- **Konum (yaklaşık veya hassas):** **Namaz vakitleri**, **kıble**, **harita**, **yakındaki mescit / ibadethane** önerileri ve ilgili **saat dilimi / yönlendirme** özellikleri. İstekler **namaz hesaplama API’lerine** (koordinat içeren **Aladhan** takvim uç noktaları dahil), **Google Haritalar Platformu** hizmetlerine veya benzeri ağ hizmetlerine gidebilir. Konumu reddetseniz, desteklendiği ölçüde **elle şehir / koordinat** kullanılabilir.

- **Yerel tercihler:** Dil, bildirim tercihleri, önbelleğe alınmış vakitler gibi veriler **cihazda** (ör. **SharedPreferences**) saklanabilir.

- **Bildirimler:** İzin verirseniz **yerel bildirimler** planlanabilir. Yeni sürümler bizden seyrek **duyurular** da alabilir (ör. uygulama ya da vakitler hakkında). Bunun için uygulama, telefonunuzu **Firebase Cloud Messaging**’de (Google) uygulama dilinizin kanalına abone eder; Google bunun için kurulumun bir numarasını kullanır. Hesap gerekmez, biz bunun için cihaz listesi tutmayız. Ayarlar → “Nida’dan duyurular”dan kapatabilirsiniz.

- **Kullanım analitiği (toplulaştırılmış):** **Firebase Analytics** (Google) ile özellik kullanımı ve kararlılığa ilişkin **toplulaştırılmış** sinyaller işlenebilir; sağlayıcı altyapısına tipik teknik tanımlayıcılar gidebilir.

- **Kendi kullanım istatistiğimiz:** Uygulamayı açtığınız gün bir kez, **Supabase** üzerinde barındırılan kendi veri tabanımıza kısa bir kayıt gönderilir: uygulama dili, ana şehrinizin ülkesi, işletim sistemi, uygulamanın derleme numarası ve yalnızca bu iş için üretilen rastgele bir numara. Bunu, uygulamayı hangi dilde kaç kişinin kullandığını görmek için kullanırız. Numara hesabınıza, adınıza, e-postanıza ya da bildirim adresinize bağlanmaz; şehriniz ve konumunuz gönderilmez. Günlük kayıtlar 90 gün sonra, bir yıl açılmayan kurulumların kaydı da bu sürenin sonunda silinir. Sonrasında yalnızca numara içermeyen toplamlar kalır.

- **İstatistikte profil yanıtları:** Yaş aralığınız, cinsiyetiniz ve sonradan Müslüman olup olmadığınız sorularını yanıtlarsanız bu yanıtlar istatistikte kullanılır. Adınız ve e-postanız olmadan kendi istatistiğimize ve Firebase Analytics’e gönderilir. Uygulama göndermeden önce ayrıca sormaz. Yanıt vermek isteğe bağlıdır ve her özellik yanıtsız da çalışır. 18 yaşından küçükseniz ya da yaş aralığınızı belirtmediyseniz gönderilmez. Müslüman olduğunuz ay ve yıl gönderilmez. Yanıtınızı istediğiniz zaman değiştirebilirsiniz; istatistiğimizde yeni yanıt eskisinin yerine geçer. Önceki bazı sürümlerde “Yanıtlarım istatistikte kullanılsın” seçeneği vardır ve bu yanıtlar yalnızca o açıkken gönderilir. Daha yeni sürümlerde bu seçenek yoktur: onlara güncelleyince, daha önce verdiğiniz yanıtlar seçenek kapalı olsa bile gönderilir. Onlardan da eski sürümler bu yanıtları, ay ve yıl dahil, Firebase Analytics’e gönderiyordu.

- **Yazı tipleri ve medya:** **Google Fonts** vb. üzerinden indirme; **GitHub / CDN** üzerinden mevsimsel içerik ve çeviriler.

- **Sizin gönderdiğiniz destek içeriği:** Hata bildirimi veya destek akışında yazdıklarınız **destek** amacıyla işlenir.

### 4. Hukuki dayanaklar (ör. KVKK / GDPR kavramları)

Hizmetin ifası, **açık rıza** (konum/bildirim izinleri), **meşru menfaat** (güvenlik, toplulaştırılmış analitik) gibi unsurlara dayanılabilir.

### 5. Paylaşım ve işleyenler

Kişisel verilerinizi **satmıyoruz**. Özelliklerin çalışması için **Google** (Firebase Analytics, Haritalar Platformu, barındırılan varlıklar), **Supabase** (isteğe bağlı hesap, eşitleme, forum ve kendi kullanım istatistiğimiz), **Aladhan**, **GitHub / jsDelivr**, **Apple / Google** (mağaza ve platform) gibi sağlayıcılara aktarım olabilir; her birinin kendi politikası geçerlidir.

### 6. Saklama

Cihaz verisi, silme / uygulamayı kaldırma veya üzerine yazma ile değişir. Sunucu tarafı saklama, ilgili sağlayıcı politikasına bağlıdır. Kendi kullanım istatistiğimizde günlük kayıtlar 90 gün, kurulum kaydı son açılıştan sonra bir yıl ya da hesabı uygulamadan silene kadar saklanır.

### 7. Haklarınız

Cihaz ayarlarından izinleri kaldırabilir, destekleniyorsa manuel konum kullanabilir, platformun sunduğu analitik / izleme sınırlarını kullanabilir veya uygulamayı kaldırabilirsiniz.

### 7.1 Veri silme (data deletion)

Kişisel verilerinizin silinmesini **istediğiniz zaman** talep edebilirsiniz. Hesabınızı uygulamanın içinden kendiniz de silebilirsiniz: [hesap silme](https://www.nidaadhan.com/delete-account#tr).

**Nasıl talep edilir**

1. **ismailaram94@gmail.com** veya **support@nidaadhan.com** adresine e-posta gönderin.
2. Konu satırı: **Veri silme talebi** (veya **Data deletion request**).
3. Varsa Nida hesabınızın e-postasını ve Google Play / App Store bilgisini yazın.

**Neyi sileriz:** isteğe bağlı Nida hesabı, hesaba bağlı bulut tercihleri, kontrolümüzdeki forum profili verileri ve elimizde kalan destek iletileri. İşlem **30 gün** içinde tamamlanır. Cihazda kalan veriler için uygulamayı kaldırın veya uygulama verisini silin. Bu sayfanın başındaki **Data deletion** bölümü aynı sürecin tam metnidir.

### 8. Çocuklar

Uygulama çocuklardan özel olarak veri toplamak üzere yönlendirilmemiştir; ebeveynler izinleri denetlemelidir.

### 9. Yurt dışına aktarım

Sağlayıcılar veriyi kendi ülkelerinde işleyebilir.

### 10. Değişiklikler

Bu metin güncellenebilir; “Last updated” tarihi değişir.

### 11. İletişim

Sorular, erişim talepleri veya **veri silme talepleri**: **ismailaram94@gmail.com** veya **support@nidaadhan.com**. Silme için bu sayfanın başındaki **Data deletion** bölümünü izleyin.

---

## العربية

### 1. النطاق

تنطبق هذه السياسة على تطبيق **نيدا** والمحتوى العام المستضاف في هذا المستودع (مثل التسليم عبر **jsDelivr** و**raw.githubusercontent.com**). المواقع الخارجية التي تفتحها من التطبيق لها سياساتها الخاصة.

### 2. الحسابات

حساب نيدا **اختياري**. أوقات الصلاة والقرآن والقبلة وغيرها من الميزات الأساسية تعمل **دون تسجيل الدخول**. إذا أنشأت حساباً (بريد وكلمة مرور) يُستخدم للمزامنة السحابية الاختيارية ومنتدى المجتمع.

### 3. أنواع البيانات والأغراض

قد يعالج التطبيق، حسب الأذونات:

- **الموقع:** لأوقات الصلاة والقبلة والخرائط والأماكن القريبة والمنطقة الزمنية/التوجيه؛ وقد تُرسل طلبات إلى واجهات مثل **Aladhan** و**Google Maps Platform** وخدمات أخرى.

- **إعدادات محلية:** تُخزَّن على الجهاز (مثل التفضيلات والذاكرة المؤقتة).

- **الإشعارات:** إشعارات **محلية** عند التفعيل.

- **التحليلات المجمعة:** قد يُستخدم **Firebase Analytics** (Google).

- **الخطوط والوسائط:** تنزيل خطوط (مثل Google Fonts) ومحتوى بعيد من **GitHub / CDN**.

- **رسائل الدعم:** ما تكتبه في التقارير يُعالج للدعم.

**إحصاءات الاستخدام الخاصة بنا:** مرة واحدة في اليوم عند فتح التطبيق يُرسَل سجل قصير إلى قاعدة بياناتنا (Supabase): لغة التطبيق، وبلد مدينتك الرئيسية، ونظام التشغيل، ورقم إصدار التطبيق، مع رقم عشوائي غير مرتبط بحسابك. لا تُرسَل مدينتك ولا موقعك. تُحذف السجلات اليومية بعد 90 يومًا، وسجل التثبيت الذي لم يُفتح منذ سنة. إذا أجبت عن أسئلة الفئة العمرية والجنس وما إذا كنت قد اعتنقت الإسلام لاحقًا، فإن إجاباتك تُستخدم في الإحصاءات (لدينا وفي Firebase Analytics) من دون اسمك أو بريدك، ولا يسألك التطبيق عن ذلك بشكل منفصل. الإجابة اختيارية، ولا تُرسَل لمن هم دون 18 عامًا. بعض الإصدارات السابقة فيها خيار «استخدام إجاباتي في الإحصاءات» ولا ترسلها إلا عند تفعيله؛ والإصدارات الأحدث لا تتضمن هذا الخيار، وبعد التحديث إليها تُرسَل الإجابات السابقة أيضًا حتى لو كان معطّلًا. والإصدارات الأقدم من ذلك كانت ترسل هذه الإجابات إلى Firebase Analytics.

### 4. الأساس القانوني

تقديم الخدمة، **الموافقة** للأذونات، والمصالح المشروعة حيث ينطبق القانون.

### 5. المشاركة

لا نبيع بياناتك الشخصية؛ قد تُنقل البيانات إلى مزودي البنية التحتية المذكورين أعلاه وفق سياساتهم.

### 6. الاحتفاظ

البيانات المحلية تبقى حتى مسح التطبيق أو إزالته؛ الاحتفاظ على خوادم المزودين وفق سياساتهم.

### 7. خياراتك

إدارة الأذونات في إعدادات النظام، الموقع اليدوي حيث يتوفر، أو إلغاء التثبيت.

### 7.1 حذف البيانات

يمكنك طلب حذف بياناتك الشخصية في أي وقت. أرسل بريداً إلى **ismailaram94@gmail.com** أو **support@nidaadhan.com** بعنوان **Data deletion request**، مع بريد حساب نيدا إن وُجد. نحذف الحساب والإعدادات السحابية وبيانات الملف الشخصي في المنتدى التي نتحكم بها ورسائل الدعم المتبقية خلال **30 يوماً**. بيانات الجهاز تُحذف بإزالة التطبيق أو مسح بيانات التطبيق.

### 8. الأطفال

التطبيق غير موجه لجمع بيانات الأطفال بشكل خاص؛ يُنصح بإشراف الوالدين.

### 9. التحويلات الدولية

قد تتم المعالجة خارج بلدك وفق ضمانات المزود.

### 10. التغييرات

قد نحدّث هذه السياسة؛ يتغير تاريخ “آخر تحديث”.

### 11. التواصل

للأسئلة أو **طلب حذف البيانات**: **ismailaram94@gmail.com** أو **support@nidaadhan.com**. انظر قسم **Data deletion** أعلى هذه الصفحة.

---

## Português

### 1. Âmbito

Esta política aplica-se à app **Nida** e a conteúdos **públicos** deste repositório (p.ex. via **jsDelivr** / **raw.githubusercontent.com**). Sites de terceiros abertos a partir da app têm políticas próprias.

### 2. Contas

Uma conta Nida é **opcional**. As funções principais funcionam **sem iniciar sessão**. Se criar uma conta (e-mail e palavra-passe), ela serve para a **sincronização na nuvem** opcional e para o **fórum**.

### 3. Dados e finalidades

Consoante permissões: **localização** (horários de oração, Qibla, mapas, locais próximos, fuso horário), pedidos a APIs (incl. **Aladhan**) e **Google Maps Platform**; **definições locais** no dispositivo; **notificações locais**; **Firebase Analytics** (agregado); **tipos de letra / multimédia** (ex.: Google Fonts, GitHub/CDN); mensagens de **suporte** que enviar.

**Estatísticas próprias:** Uma vez por dia, ao abrir a app, é enviado um registo curto para a nossa base de dados (Supabase): idioma da app, país da sua cidade principal, sistema operativo e número da versão, com um número aleatório não ligado à sua conta. A cidade e a localização não são enviadas. Os registos diários são apagados após 90 dias e os de instalações não abertas durante um ano também. Se responder às perguntas sobre a faixa etária, o género e se abraçou o Islão mais tarde, as respostas são usadas nas estatísticas (nossas e do Firebase Analytics), sem o seu nome nem e-mail, e a app não pergunta em separado antes de as enviar. Responder é opcional; nunca são enviadas para menores de 18 anos. Algumas versões anteriores têm a opção “Usar as minhas respostas nas estatísticas” e só as enviam quando está ativada; as versões mais recentes já não têm essa opção e, depois de atualizar, as respostas já dadas são enviadas mesmo que estivesse desativada. As versões ainda mais antigas enviavam estas respostas ao Firebase Analytics.

### 4. Bases legais

Execução do serviço, **consentimento** (permissões), **interesses legítimos** (ex.: analítica agregada), conforme a lei aplicável.

### 5. Partilha

Não vendemos dados pessoais; subcontratantes incluem **Google**, **Aladhan**, **GitHub/jsDelivr**, **Apple/Google** como plataformas.

### 6. Conservação

Dados locais até apagar dados da app / desinstalar; servidores conforme políticas dos fornecedores.

### 7. Os seus direitos

Gerir permissões, usar localização manual quando disponível, opções do sistema para analíticas, ou desinstalar.

### 7.1 Eliminação de dados

Pode pedir a eliminação dos seus dados pessoais a qualquer momento. Envie um e-mail para **ismailaram94@gmail.com** ou **support@nidaadhan.com** com o assunto **Data deletion request** e o e-mail da conta Nida (se existir). Eliminamos a conta, as preferências na nuvem, os dados de perfil do fórum que controlamos e as mensagens de suporte que ainda guardamos, no prazo de **30 dias**. Dados só no dispositivo: limpe os dados da app ou desinstale.

### 8. Crianças

A app não se destina a recolher dados de crianças para além do necessário às funções gerais.

### 9. Transferências internacionais

Os fornecedores podem processar dados fora do seu país.

### 10. Alterações

Podemos atualizar esta política; a data “Last updated” muda.

### 11. Contacto

Perguntas ou **pedidos de eliminação de dados**: **ismailaram94@gmail.com** ou **support@nidaadhan.com**. Siga a secção **Data deletion** no topo desta página.

---

## Español

### 1. Alcance

Esta política se aplica a la app **Nida** y al contenido **público** de este repositorio (p. ej. **jsDelivr** / **raw.githubusercontent.com**). Los sitios web de terceros tienen sus propias políticas.

### 2. Cuentas

Una cuenta Nida es **opcional**. Las funciones principales funcionan **sin iniciar sesión**. Si creas una cuenta (correo y contraseña), se usa para la **sincronización en la nube** opcional y para el **foro**.

### 3. Datos y fines

Según permisos: **ubicación** (horarios de oración, quibla, mapas, lugares cercanos, huso horario), solicitudes a APIs (incl. **Aladhan**) y **Google Maps Platform**; **ajustes locales** en el dispositivo; **notificaciones locales**; **Firebase Analytics** (agregado); **fuentes / multimedia** (p. ej. Google Fonts, GitHub/CDN); mensajes de **soporte** que envíe.

**Estadísticas propias:** Una vez al día, al abrir la app, se envía un registro breve a nuestra base de datos (Supabase): idioma de la app, país de tu ciudad principal, sistema operativo y número de versión, con un número aleatorio no vinculado a tu cuenta. No se envían la ciudad ni la ubicación. Los registros diarios se borran a los 90 días y los de instalaciones sin abrir durante un año también. Si respondes a las preguntas sobre tu grupo de edad, tu sexo y si abrazaste el islam más tarde, las respuestas se usan en las estadísticas (nuestras y de Firebase Analytics), sin tu nombre ni tu correo, y la app no pregunta aparte antes de enviarlas. Responder es opcional; nunca se envían si eres menor de 18 años. Algunas versiones anteriores tienen la opción «Usar mis respuestas en las estadísticas» y solo las envían cuando está activada; las versiones más nuevas ya no la tienen y, después de actualizar, las respuestas ya dadas se envían aunque estuviera desactivada. Las versiones aún más antiguas enviaban estas respuestas a Firebase Analytics.

### 4. Bases legales

Prestación del servicio, **consentimiento** (permisos), **intereses legítimos** (p. ej. analítica agregada), según la ley aplicable.

### 5. Cesiones

No vendemos datos personales; proveedores como **Google**, **Aladhan**, **GitHub/jsDelivr**, **Apple/Google** (plataforma).

### 6. Conservación

Datos locales hasta borrar datos de la app / desinstalar; servidores según políticas del proveedor.

### 7. Tus opciones

Permisos en ajustes del sistema, ubicación manual si existe, opciones de analíticas del sistema o desinstalar.

### 7.1 Eliminación de datos

Puedes solicitar la eliminación de tus datos personales en cualquier momento. Envía un correo a **ismailaram94@gmail.com** o **support@nidaadhan.com** con el asunto **Data deletion request** y el correo de tu cuenta Nida (si tienes una). Eliminamos la cuenta, las preferencias en la nube, los datos de perfil del foro que controlamos y los mensajes de soporte que aún conservamos, en un plazo de **30 días**. Datos solo en el dispositivo: borra los datos de la app o desinstálala.

### 8. Menores

La app no está dirigida a recopilar datos de menores más allá de lo necesario para sus funciones.

### 9. Transferencias internacionales

Los proveedores pueden procesar datos fuera de tu país.

### 10. Cambios

Podemos actualizar esta política; cambia la fecha “Last updated”.

### 11. Contacto

Preguntas o **solicitudes de eliminación de datos**: **ismailaram94@gmail.com** o **support@nidaadhan.com**. Sigue la sección **Data deletion** al inicio de esta página.

---

## Deutsch

### 1. Geltungsbereich

Diese Richtlinie gilt für die **Nida**-App und **öffentliche** Inhalte in diesem Repository (z. B. über **jsDelivr** / **raw.githubusercontent.com**). Websites Dritter haben eigene Richtlinien.

### 2. Konten

Ein Nida-Konto ist **optional**. Die Kernfunktionen laufen **ohne Anmeldung**. Wenn Sie ein Konto erstellen (E-Mail und Passwort), dient es der optionalen **Cloud-Synchronisierung** und dem **Community-Forum**.

### 3. Daten und Zwecke

Je nach Berechtigungen: **Standort** (Gebetszeiten, Qibla, Karten, nahe Orte, Zeitzone), Anfragen an APIs (u. a. **Aladhan**) und **Google Maps Platform**; **lokale Einstellungen** auf dem Gerät; **lokale Benachrichtigungen**; **Firebase Analytics** (aggregiert); **Schriftarten/Medien** (z. B. Google Fonts, GitHub/CDN); **Support**-Nachrichten von Ihnen.

**Eigene Statistik:** Einmal am Tag, wenn Sie die App öffnen, wird ein kurzer Eintrag an unsere eigene Datenbank (Supabase) gesendet: App-Sprache, Land Ihres Hauptorts in der App, Betriebssystem und Versionsnummer, mit einer Zufallsnummer, die nicht mit Ihrem Konto verknüpft ist. Stadt und Standort werden nicht gesendet. Tageseinträge werden nach 90 Tagen gelöscht, Einträge von Installationen, die ein Jahr nicht geöffnet wurden, ebenfalls. Wenn Sie die Fragen nach Altersgruppe, Geschlecht und danach, ob Sie den Islam später angenommen haben, beantworten, fließen die Antworten ohne Ihren Namen und Ihre E-Mail in Statistiken (unsere und Firebase Analytics) ein; die App fragt vor dem Senden nicht gesondert nach. Die Antworten sind freiwillig; bei Personen unter 18 Jahren werden sie nie gesendet. Einige frühere Versionen haben die Einstellung „Meine Antworten für Statistiken nutzen“ und senden die Antworten nur, wenn sie eingeschaltet ist. Neuere Versionen haben diese Einstellung nicht mehr: Nach dem Update werden bereits gegebene Antworten auch dann gesendet, wenn sie ausgeschaltet war. Noch ältere Versionen haben diese Antworten an Firebase Analytics gesendet.

### 4. Rechtsgrundlagen

Vertragserfüllung, **Einwilligung** (Berechtigungen), **berechtigte Interessen** (z. B. aggregierte Analytik), soweit anwendbar.

### 5. Weitergabe

Wir verkaufen keine personenbezogenen Daten; Anbieter wie **Google**, **Aladhan**, **GitHub/jsDelivr**, **Apple/Google** (Plattform).

### 6. Aufbewahrung

Lokale Daten bis App-Daten löschen / deinstallieren; Server gemäß Anbieterpolitik.

### 7. Ihre Wahlmöglichkeiten

Berechtigungen in den Systemeinstellungen, manueller Standort falls verfügbar, Systemoptionen zur Analytik oder Deinstallation.

### 7.1 Datenlöschung

Sie können jederzeit die Löschung Ihrer personenbezogenen Daten beantragen. Senden Sie eine E-Mail an **ismailaram94@gmail.com** oder **support@nidaadhan.com** mit dem Betreff **Data deletion request** und der E-Mail Ihres Nida-Kontos (falls vorhanden). Wir löschen das Konto, cloudbasierte Einstellungen, von uns kontrollierte Forum-Profildaten und noch vorhandene Support-Nachrichten innerhalb von **30 Tagen**. Daten nur auf dem Gerät: App-Daten löschen oder die App deinstallieren.

### 8. Kinder

Die App richtet sich nicht darauf, gezielt Daten von Kindern zu erheben.

### 9. Internationale Übermittlungen

Anbieter können außerhalb Ihres Landes verarbeiten.

### 10. Änderungen

Wir können diese Richtlinie aktualisieren; das Datum „Last updated“ ändert sich.

### 11. Kontakt

Fragen oder **Löschanträge**: **ismailaram94@gmail.com** oder **support@nidaadhan.com**. Siehe den Abschnitt **Data deletion** oben auf dieser Seite.

---

## Nederlands

### 1. Toepassingsgebied

Dit beleid geldt voor de **Nida**-app en **openbare** inhoud in deze repository (bijv. via **jsDelivr** / **raw.githubusercontent.com**). Websites van derden hebben een eigen beleid.

### 2. Accounts

Een Nida-account is **optioneel**. De kernfuncties werken **zonder inloggen**. Als u een account aanmaakt (e-mail en wachtwoord), wordt het gebruikt voor optionele **cloudsynchronisatie** en het **communityforum**.

### 3. Gegevens en doeleinden

Afhankelijk van toestemmingen: **locatie** (gebedstijden, qibla, kaarten, nabije locaties, tijdzone), verzoeken naar API’s (o.a. **Aladhan**) en **Google Maps Platform**; **lokale voorkeuren** op het apparaat; **lokale meldingen**; **Firebase Analytics** (geaggregeerd); **lettertypen/media** (bijv. Google Fonts, GitHub/CDN); door u verzonden **support**berichten.

**Eigen statistieken:** Eén keer per dag, wanneer u de app opent, wordt een kort record naar onze eigen database (Supabase) gestuurd: app-taal, land van uw hoofdlocatie, besturingssysteem en versienummer, met een willekeurig nummer dat niet aan uw account is gekoppeld. Stad en locatie worden niet verstuurd. Dagrecords worden na 90 dagen verwijderd, en records van installaties die een jaar niet zijn geopend ook. Als u de vragen over uw leeftijdsgroep, uw geslacht en of u later moslim bent geworden beantwoordt, worden de antwoorden zonder uw naam en e-mailadres gebruikt in statistieken (van ons en Firebase Analytics); de app vraagt dit niet apart voordat ze worden verstuurd. Antwoorden is optioneel; voor personen onder 18 jaar worden ze nooit verstuurd. Sommige eerdere versies hebben de instelling “Mijn antwoorden gebruiken voor statistieken” en versturen ze alleen als die aan staat. Nieuwere versies hebben die instelling niet meer: na het bijwerken worden eerder gegeven antwoorden verstuurd, ook als de instelling uit stond. Nog oudere versies stuurden deze antwoorden naar Firebase Analytics.

### 4. Rechtsgrondslagen

Dienstverlening, **toestemming** (machtigingen), **gerechtvaardigde belangen** (bijv. geaggregeerde analytics), voor zover van toepassing.

### 5. Delen

Wij verkopen geen persoonsgegevens; verwerkers kunnen **Google**, **Aladhan**, **GitHub/jsDelivr**, **Apple/Google** (platform) omvatten.

### 6. Bewaring

Lokale gegevens tot wis app-gegevens / deïnstallatie; serverbewaring volgens leveranciers.

### 7. Uw keuzes

Machtigingen beheren, handmatige locatie indien beschikbaar, systeemopties voor analytics, of deïnstalleren.

### 7.1 Gegevens verwijderen

U kunt op elk moment verzoeken uw persoonsgegevens te laten verwijderen. Stuur een e-mail naar **ismailaram94@gmail.com** of **support@nidaadhan.com** met als onderwerp **Data deletion request** en het e-mailadres van uw Nida-account (indien aanwezig). Wij verwijderen het account, cloudvoorkeuren, forumprofielgegevens die wij beheren en nog bewaarde supportberichten binnen **30 dagen**. Gegevens alleen op het apparaat: wis app-gegevens of deïnstalleer de app.

### 8. Kinderen

De app is niet gericht op het verzamelen van gegevens van kinderen.

### 9. Internationale doorgifte

Leveranciers kunnen buiten uw land verwerken.

### 10. Wijzigingen

We kunnen dit beleid bijwerken; de datum “Last updated” wijzigt.

### 11. Contact

Vragen of **verzoeken tot gegevensverwijdering**: **ismailaram94@gmail.com** of **support@nidaadhan.com**. Volg de sectie **Data deletion** bovenaan deze pagina.

---

## Kurdî (Kurmancî)

### 1. Berfirehî

Ev polîtîka ji bo sepanê **Nida** û naveroka **giştî** ya vê repoyê derbas dibe (mînak ji rêya **jsDelivr** / **raw.githubusercontent.com**). Malperên sêyemîn polîtîkayên xwe yên cuda ne.

### 2. Hesab

Hesabê Nida **bijarte ye**. Taybetmendiyên bingehîn **bê têketin** dixebitin. Heke hûn hesab çêkin (e-name û şîfre), ji bo **hevhengiya ewrê** ya bijarte û **foruma civakê** tê bikaranîn.

### 3. Daney û armanc

Li gorî destûrên cihaz: **cih** (demên nimêjê, qîbla, nexşe, cihên nêzîk, demjimêr), daxwazên API (tevî **Aladhan**) û **Google Maps Platform**; **mêranên li ser cihazê**; **ragihartinên herêmî**; **Firebase Analytics** (komkirin); **font û medya** (mînak Google Fonts, GitHub/CDN); peyamanên **piştgiriyê** ku hûn dişînin.

**Statîstîkên me bi xwe:** Rojê carekê, dema hûn sepanê vedikin, tomareke kurt ji danegeha me (Supabase) re tê şandin: zimanê sepanê, welatê bajarê we yê sereke, pergala xebitandinê û hejmara guhertoyê, bi hejmareke rasthatî ya ku bi hesabê we ve ne girêdayî ye. Bajar û cihê we nayên şandin. Tomarên rojane piştî 90 rojan tên jêbirin; tomara sazkirina ku salekê nehatiye vekirin jî tê jêbirin. Heke hûn bersiva pirsên li ser koma temenê we, zayenda we û ka hûn paşê bûne misilman bidin, ev bersiv bêyî nav û e-nameya we di statîstîkan de (yên me û Firebase Analytics) tên bikaranîn; sepan berî şandinê cuda napirse. Bersivdan bijarte ye; ji bo kesên di bin 18 salî de qet nayên şandin. Di hin guhertoyên berê de vebijarka “Bersivên min di statîstîkê de werin bikaranîn” heye û bersiv tenê dema ew vekirî be tên şandin. Di guhertoyên nûtir de ev vebijark tune ye: piştî nûvekirinê bersivên ku we berê dane jî tên şandin, heta ku ew girtî bûya jî. Guhertoyên hîn kevntir ev bersiv ji Firebase Analytics re dişandin.

### 4. Bingehên qanûnî

 pêşkêşkirina xizmetê, **razîbûn** (destûr), **berjewendiyên rewa** (mînak analîtîk a komkirî), li gorî qanûnê.

### 5. Parvekirin

Em daneyên şexsî difroşin na; pêşkêvan wek **Google**, **Aladhan**, **GitHub/jsDelivr**, **Apple/Google** dibe.

### 6. Hilanîn

Daneyên herêmî heta jêbirin an rakeirin; server li gorî polîtîkayên pêşkêvan.

### 7. Hilbijartinên we

Rêveberiya destûran, cihê destî heke hebe, vebijarkên analîtîkê ya pergalê, an rakeirin.

### 7.1 Jêbirina daneyan

Hûn dikarin her dem daxwaza jêbirina daneyên xwe yên şexsî bikin. E-nameyekê ji **ismailaram94@gmail.com** an **support@nidaadhan.com** re bi mijara **Data deletion request** û e-nameya hesabê Nida (heke hebe) bişînin. Em hesab, mîhengên ewrê, daneyên profîla forumê yên di bin kontrola me de û peyamên piştgiriyê yên mayî di nav **30 rojan** de jê dibin. Daneyên tenê li ser cihazê: daneyên sepanê paqij bikin an sepanê rakin.

### 8. Zarok

Sepan ne ji bo komkirina daneyên zarokan hatiye armanc kirin.

### 9. Veguheztina navneteweyî

Pêşkêvan dibe ku li derveyî welatê we bixebitin.

### 10. Guherîn

Em dikarin vê polîtîkayê nûve bikin; dîroka “Last updated” diguhere.

### 11. Têkilî

Pirs an **daxwazên jêbirina daneyan**: **ismailaram94@gmail.com** an **support@nidaadhan.com**. Beşa **Data deletion** a serê rûpelê bişopînin.

---

## کوردی (سۆرانی)

### 1. دەستپێک

ئەم سیاسەتە بۆ ئەپی **نیدا** و ناوەڕۆکی **گشتی** ئەم ڕیپۆزیتۆریە جێبەجێ دەبێت (بۆ نموونە لە ڕێگەی **jsDelivr** و **raw.githubusercontent.com**). ماڵپەڕەکانی تر سیاسەتی تایبەت بە خۆیان هەیە.

### 2. هەژمار

هەژماری نیدا **ئارەزوومەندانەیە**. تایبەتمەندییە سەرەکییەکان **بەبێ چوونەژوورەوە** کاردەکەن. ئەگەر هەژمار دروست بکەیت (ئیمەیڵ و وشەی نهێنی)، بۆ **هاوکاتکردن لە هەور** و **مەکۆی کۆمەڵگە** بەکاردێت.

### 3. داتا و مەبەست

بەپێی مۆڵەتەکان: **شوێن** (کاتەکانی نوێژ، قیبلە، نەخشە، شوێنە نزیکەکان، ناوچەی کات)، داواکاری بۆ API (وەک **Aladhan**) و **Google Maps Platform**؛ **هەڵبژاردنەکانی ناو ئامێر**؛ **ئاگادارکردنەوەی ناوخۆیی**؛ **Firebase Analytics** (کۆکراوە); **فۆنت و میدیا** (وەک Google Fonts، GitHub/CDN); نامەکانی **پشتگیری** کە دەنێریت.

**ئاماری خۆمان:** ڕۆژی جارێک، کاتێک ئەپەکە دەکەیتەوە، تۆمارێکی کورت بۆ بنکەدراوەی خۆمان (Supabase) دەنێردرێت: زمانی ئەپەکە، وڵاتی شارە سەرەکییەکەت، سیستەمی کارپێکردن و ژمارەی وەشان، لەگەڵ ژمارەیەکی هەڕەمەکی کە بە هەژمارەکەتەوە نەبەستراوە. شار و شوێنەکەت نانێردرێن. تۆمارە ڕۆژانەکان دوای ٩٠ ڕۆژ دەسڕێنەوە، هەروەها تۆماری ئەو دامەزراندنانەی ساڵێک نەکراونەتەوە. ئەگەر وەڵامی پرسیارەکانی گرووپی تەمەن، ڕەگەز و ئەوەی دواتر موسڵمان بوویت یان نا بدەیتەوە، وەڵامەکانت بەبێ ناو و ئیمەیڵت لە ئاماردا (هی خۆمان و Firebase Analytics) بەکاردێن؛ ئەپەکە پێش ناردن بە جیا ناپرسێت. وەڵامدانەوە ئارەزوومەندانەیە؛ بۆ کەسانی خوار ١٨ ساڵ هەرگیز نانێردرێن. هەندێک وەشانی پێشوو هەڵبژاردنی «وەڵامەکانم لە ئاماردا بەکاربهێنرێن»یان تێدایە و تەنها کاتێک چالاک بێت دەیاننێرن. وەشانە نوێترەکان ئەم هەڵبژاردنەیان نییە: دوای نوێکردنەوە، ئەو وەڵامانەی پێشتر داوتن دەنێردرێن، تەنانەت ئەگەر ناچالاکیش بووبێت. وەشانە لەوەش کۆنترەکان ئەم وەڵامانەیان بۆ Firebase Analytics دەنارد.

### 4. بنەمای یاسایی

جێبەجێکردنی خزمەت، **ڕەزامەندی** (مۆڵەتەکان)، **بەرژەوەندی یاسایی** (وەک analîtîk a komkirî).

### 5. هاوبەشکردن

ئێمە داتای کەسی نافروشین؛ دابینکەرەکان وەک **Google**، **Aladhan**، **GitHub/jsDelivr**، **Apple/Google** دەبن.

### 6. هێشتنەوە

داتای ناو ئامێر تا سڕینەوە یان سڕینەوەی ئەپ؛ سێرڤەر بەپێی سیاسەتی دابینکەر.

### 7. هەڵبژاردنەکان

ڕێکخستنی مۆڵەتەکان، شوێنی دەستی ئەگەر هەبێت، هەڵبژاردەکانی analîtîk ی سیستەم، یان سڕینەوەی ئەپ.

### 7.1 سڕینەوەی داتا

دەتوانیت هەر کات داوای سڕینەوەی داتای کەسی بکەیت. ئیمەیڵ بنێرە بۆ **ismailaram94@gmail.com** یان **support@nidaadhan.com** بە بابەتی **Data deletion request** و ئیمەیڵی هەژماری نیدا (ئەگەر هەبێت). هەژمار، ڕێکخستنەکانی هەور، داتای پرۆفایلی مەکۆ کە لە ژێر کۆنترۆڵماندایە و نامەکانی پشتگیریی ماوە لە ماوەی **30 ڕۆژ**دا دەسڕینەوە. داتای تەنها لەسەر ئامێر: داتای ئەپ بسڕەوە یان ئەپ بسڕەوە.

### 8. منداڵان

ئەپەکە بۆ کۆکردنەوەی داتای تایبەت بە منداڵان نییە.

### 9. گواستنەوەی نێودەوڵەتی

دابینکەران لە دەرەوەی وڵاتەکەت دەتوانن داتا پرۆسێس بکەن.

### 10. گۆڕانکاری

دەتوانین ئەم سیاسەتە نوێ بکەینەوە؛ بەرواری “Last updated” دەگۆڕێت.

### 11. پەیوەندی

پرسیار یان **داوای سڕینەوەی داتا**: **ismailaram94@gmail.com** یان **support@nidaadhan.com**. بەشی **Data deletion** لە سەرەوەی ئەم پەیجە ببینە.

---

*This document is provided for transparency. It is not a substitute for legal advice. Align your App Store “App Privacy” answers with the data types you actually collect.*
