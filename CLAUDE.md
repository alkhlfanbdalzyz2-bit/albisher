# موقع الشيخ بدر البشر — baderalbisher.com

- الموقع ملف واحد `index.html`، ينشر تلقائياً على Netlify (موقع sunny-gelato-da643f، siteId 95ea2c96-5a63-47f9-9c6a-b7c33ac7900e) من فرع `main` عند كل push.
- الهوية نفس موقع النفيس (alnufaisqrn): أسود سبجي #0A0E0C · عاجي #F3E9CF · ذهب #D9B45F، خطوط Alexandria + IBM Plex Sans Arabic + Amiri Quran، والنجمة الثمانية الذهبية. الوضع الليلي هو الافتراضي.
- المستخدم (بو عمر) يعطي الأوامر، وClaude يضيف المحتوى ويرفع على GitHub.

## إضافة محتوى
كل المحتوى في مصفوفات أعلى السكربت في `index.html`:
- سورة في المصحف: أضف `yt`, `ytTitle`, `ytYear` لعنصرها في `SURAHS`.
- تلاوة مميزة: عنصر جديد في `RECITATIONS` — `{id, title, surah, year, yt}` (id لا يتكرر).
- المصحف المعلم: `MUALLEM`. الأناشيد: `ANASHEED`.
- الدروس: `LECTURES` — `type` يكون `podcast` أو `lecture` أو `khutba` (تبويبات الصفحة).
- «جديد الشيخ» في الرئيسية: أضف المفتاح `نوع:رقم` في أعلى `LATEST` (الأنواع: surah, recitation, muallem, nasheed, lecture). أول عنصر عليه شارة «جديد» وهو اللي يشتغل من زر «استمع للجديد».

## روابط الأقسام
`/#quran` `/#recitations` `/#muallem` `/#lectures` `/#anasheed` `/#adhkar` `/#favourites` `/#about` `/#accounts` — و`?intro=1` يعيد المدخل للمعاينة.

## التشغيل
- الاستماع: مشغّل يوتيوب مخفي (IFrame API) مع شريط تشغيل (التالي/السابق/تقديم) وMedia Session لشاشة القفل.
- المشاهدة: نافذة فيديو من زر الكاميرا في المشغّل أو بالضغط على الغلاف.
- التخزين المحلي: `bader-favs` المفضلة، `bader-listened` تقدّم المصحف، `bader-last` آخر تشغيل، `dh-*` عدّاد الأذكار، `bader-theme2` الوضع.
- عند تعديل ملفات ثابتة غير index.html: ارفع رقم الكاش `V` في `sw.js`.

## ممنوعات
- لا موسيقى. لا أسماء/شخصيات بنات. لا تكتب «جمعة مباركة» — اكتب «يوم الجمعة».
