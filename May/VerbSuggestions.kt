package may.keyboard

/**
 * محرك اقتراحات الأفعال في Kotlin، منقول من verb-functions.js.
 *
 * قاعدة التصميم الأساسية:
 * - أصول الأفعال منفصلة.
 * - نهايات الضمائر منفصلة.
 * - لا توجد جداول تربط الأصل بتصريفاته أو بالضمائر مسبقًا.
 * - لا يرتبط الأصل بأي نهاية إلا داخل دالة التحويل الخاصة بمجموعته.
 * - الاقتراحات تُولّد عند الطلب فقط، دون تكرار، وبحد افتراضي صغير.
 *
 * غيّر اسم الحزمة أعلاه ليناسب مشروعك عند نقل الملف إليه.
 */
object VerbSuggestions {

    private enum class Group {
        SOUND, HOLLOW, FINAL_WEAK, DOUBLED,
        DIALECT_SPECIAL, IRREGULAR, ALIF_HAMZA
    }

    private val slots = listOf(
        "ta", "feminineTi", "feminineTa", "na", "wa", "tum", "tuwa"
    )

    private val finalWeakSuffixes = listOf(
        "يت", "ت", "وا", "ينا", "يتي", "تم", "توا", "ي"
    )

    private fun suffixFor(slot: String?): String? = when (slot) {
        "ta" -> "ت"
        "feminineTi" -> "تي"
        "feminineTa" -> "ت"
        "na" -> "نا"
        "wa" -> "وا"
        "tum" -> "تم"
        "tuwa" -> "توا"
        else -> null
    }

    private val soundRoots = listOf(
        "رجع", "وصل", "دخل", "خرج", "طلع", "نزل", "سافر", "قعد",
        "جلس", "وقف", "أكل", "شرب", "طبخ", "غسل", "نظف", "لبس",
        "خلع", "فتح", "قفل", "مسك", "ترك", "حط", "شال", "أخذ",
        "دفع", "حسب", "صرف", "كسب", "خسر", "اشتغل", "درس", "تعلم",
        "علّم", "قرأ", "كتب", "رسم", "لعب", "بدأ", "خلص", "استمر",
        "حاول", "قدر", "احتاج", "كره", "فضّل", "اختار", "قرر", "وافق",
        "رفض", "وعد", "تذكر", "عرف", "فهم", "ظن", "فكر", "زعل",
        "فرح", "ضحك", "تعب", "مرض", "طالع", "تفرج", "سمع", "شمّ",
        "لمس", "كان", "تكلم", "سأل", "جاوب", "سكت", "انتظر", "قابل",
        "طلب", "أعاد", "كرر", "أكمل", "جهز", "حضر", "تأخر", "استعجل",
        "تقدم", "تأكد", "جرب", "استخدم", "أغلق", "شغل", "تحرك", "عبر",
        "فات", "هرب", "ظهر", "طاح", "وقع", "رفع", "سحب", "جذب",
        "ربط", "قطع", "كسر", "صلح", "أصلح", "هدم", "حفر", "زرع",
        "حصد", "جمع", "فرّق", "وزع", "خلط", "فصل", "رتب", "نظم",
        "نظّف", "مسح", "كنس", "نشر", "خزن", "حفظ", "ضيّع", "فقد",
        "وجد", "دور", "بحث", "فتش", "اكتشف", "لاحظ", "راقب", "تابع",
        "راجع", "قارن", "اختبر", "فحص", "وزن", "سجّل", "نسخ", "لصق",
        "طبع", "أرسل", "استلم", "بعث", "اتصل", "حوّل", "نقل", "شارك",
        "حذف", "ثبت", "نزّل", "حمّل", "عرض", "شرح", "وضح", "فسر",
        "ترجم", "نطق", "لفظ", "همس", "صرخ", "استفسر", "ناقش", "جادل",
        "أقنع", "نصح", "حذر", "اعتذر", "شكر", "مدح", "انتقد", "اعتبر",
        "توقع", "اعتقد", "صدّق", "كذّب", "شكّ", "تأمل", "تخيل", "ركز",
        "انتبه", "استوعب", "درّب", "تمرّن", "ذاكر", "بغض", "أعجب", "استمتع",
        "انبسط", "تضايق", "انزعج", "استغرب", "اندهش", "خجل", "ارتاح", "اطمأن",
        "قلق", "توتر", "غضب", "عصّب", "هدأ", "حزن", "ابتسم", "تنفس",
        "عطس", "سعل", "تثاءب", "جاع", "عطش", "شبع", "برد", "حرّ",
        "سخن", "دفا", "شفي", "مات", "كبر", "صغر", "نقص", "قصر",
        "ثقل", "قوي", "ضعف", "نشط", "تحسن", "تغير", "تبدل", "نضج",
        "فسد", "خرب", "علق", "اشتعل", "تجمد", "طفح", "نشف", "بلل",
        "اتسخ", "توسخ", "لمع", "اجتمع", "تفرق", "اتفق", "اختلف", "تناسب",
        "توفر", "استحق", "نفع", "ضرّ", "فاد", "ساعد", "عاون", "خدم",
        "اهتم", "استقبل", "ودع", "صاحب", "رافق", "تبع", "لحق", "سبق",
        "نافس", "تعادل", "استسلم", "انتصر", "انهزم", "هدد", "سيطر", "حكم",
        "أمر", "سمح", "منع", "أجبر", "تجاهل", "احترم", "أطاع", "خالف",
        "التزم", "تهرب", "عجز", "استطاع", "استحال", "أمكن", "سهل", "خطط",
        "قصد", "استبدل", "بدل", "عدل", "صحح", "طور", "أنشأ", "اخترع",
        "ابتكر", "صنع", "فعل", "فجر", "أدار", "أشرف", "استثمر", "وفر",
        "ادخر", "استدان", "أقرض", "سدد", "كلف", "استأجر", "أجر", "امتلك",
        "ملك", "احتفظ", "حجز", "استعار", "استلف", "وهب", "تبرع", "ساهم",
        "انسحب", "غادر", "سكن", "انتقل", "هاجر", "اقترب", "ابتعد", "تجاوز",
        "اجتاز", "لجأ", "استضاف", "رحب", "صافح", "عانق", "قبّل", "ضرب",
        "رفس", "صفع", "خدش", "جرح", "قتل", "أنقذ", "دافع", "هاجم",
        "حارب", "قاتل", "تمدد", "اهتز", "ارتجف", "لوّح", "أشار", "حضن",
        "حلق", "اغتسل", "استحم", "توضأ", "أفطر", "حجّ", "اعتمر", "احتفل",
        "هنأ", "بارك", "تزين", "تجمل", "تناول", "ذاق", "تذوق", "بلع",
        "مضغ", "قلي", "شوي", "سلق", "خبز", "عجن", "عصر", "سكب",
        "ملأ", "فرغ", "شطف", "جفف", "صفّ", "كدس", "رصّ", "دهَن",
        "زين", "علّق", "فكك", "شبك", "شحن", "فرّغ", "عبأ", "ولّع",
        "أطفأ", "كشف", "ستر", "أظهر", "أنار", "أظلم", "صور", "التقط",
        "لوّن", "حلّ", "استنتج", "خمّن", "قيّم", "أنكر", "اعترف", "شهد",
        "أقسم", "حلف", "استيقظ", "نهض", "سهر", "رقد", "صحصح", "تنبه",
        "استقر", "ركب", "حمل", "نفض", "طرق", "توقف", "خطب", "تزوج",
        "طلق", "انفصل", "تصالح", "تشاجر", "تعارف", "أنجب", "ولد", "رزق",
        "أرضع", "تبنّى", "نجح", "رسب", "تفوق", "اجتهد", "فشل", "ربح",
        "استأذن", "قدّم", "سلّم", "عرّف", "راسل", "أبلغ", "أخبر", "أعلن",
        "استمع", "رقع", "خيط", "نسج", "أثبت", "صبغ", "دفن", "ذبح",
        "تأثر", "تراجع", "اعتمد", "غرس", "قطف", "قشر", "بشر", "فرم",
        "طحن", "خفق", "قلّب", "جرّع", "أمّن", "ضمن", "كفل", "تطوع",
        "حاور", "فاوض", "ساوم", "فصّل", "اختصر", "لخّص", "دوّن", "تخلص",
        "استحضر", "تنبأ", "تباطأ", "أسرع", "هرول", "ركض", "قفز", "تحمل",
        "تزحلق", "تعثر", "انزلق", "اصطدم", "قبض", "أمسك", "صفّر", "تسلق",
        "هبط", "صعد", "استكشف", "استرد", "استرجع", "حصل", "اكتسب", "صمم",
        "برمج", "حدّث", "عطّل", "سكّر", "عاين", "تفقد", "أدرك", "ابتلع",
        "اختنق", "انسكب", "انحرق", "احترق", "تسرب", "انقلب", "انحشر", "انحرف",
        "انفلت", "انطلق", "استقل", "استعمل", "انبهر", "انبثق", "انغلق", "انفضح",
        "انخدع", "انصدم", "اندفع", "اندمج", "انقسم", "انسرق", "اكتمل", "تغلب",
        "انكمش", "انتفخ", "ارتفع", "انخفض", "استعد", "استغرق", "أبدع", "تسلم",
        "أبعد", "أحرز", "أسقط", "تجنب", "أفسد", "كافح", "تدارك", "ساند",
        "تفاهم", "تعاون", "تنافس", "تشاور", "تواصل", "تبادل", "تسبب", "تعهد",
        "تفرغ", "تسوق", "تجمع", "تأهل", "تأقلم", "تكيّف", "تهاوش", "تعارك",
        "جرف", "صفّف", "سلخ", "حلب", "حرث", "غرز", "أرشف", "وثب",
        "أبحر", "انقرض", "انشطر", "انحسر", "أسرف", "ناضل", "تواعد", "غرق",
        "خطف", "قهر", "ظلم", "دعس", "دهس", "سحق", "طمر", "قصف",
        "خنق", "هزم", "صدم", "حرق", "حبس", "سجن", "طعن", "خدع",
        "كبّس", "طرد", "رجم", "ركل", "جلد", "نقع", "خزق", "كتم",
        "قحم", "طمس", "فصم", "قصم", "خرم", "خرق", "ثقب", "ثلم",
        "شرخ", "شلع", "قلب", "صعق", "لسع", "قرص", "لدغ", "جلط",
        "شلح", "فحم", "خمد", "خبط", "زنق", "زعق", "بصق", "عفس",
        "دعك", "فرك", "قرّب", "بعّد", "زوّد", "خبّط", "رزع", "لطش",
        "نشل", "شفط", "بلّش", "طنّش", "هزّأ", "فرفش", "توهق", "ورّط",
        "فضح", "بهذل", "زحف", "نبح", "خربش", "نقز", "فرج", "حصر",
        "ذهل", "بتر", "فرط", "فرش", "عدم", "حرم", "فرق", "ضغط",
        "ذكر", "رسل", "عمل", "همر", "همك", "غمس", "خرط", "كفأ",
        "حجب", "قشع", "فرد", "قذف", "ضبط", "سرق", "صبر", "ندم",
        "حسد", "بخل", "غلب", "سخر", "تألم", "ارتبك", "انحرج", "تورط",
        "تردد", "تذمر", "تشجع", "حشر",
        "زبّط", "كمّل", "كلّم", "وقّف", "طلّع", "دخّل", "رجّع", "غيّر",
        "حرّك", "أكّد", "عيّط", "دبّر", "بوّس", "عزّم", "ضيّف", "وحّش",
        "افتقد", "عشق", "غلط", "عالج", "سامح", "قبل", "زهق", "طفش",
        "قرف", "حلم", "غطس", "رقص", "سبح", "شتم", "حظر", "بلّك",
        "ركّب", "وقّع", "دلق", "غرف", "عاقب", "كافأ", "شجّع", "خوّف",
        "نبّه", "تصدّق", "داوم", "وظّف", "رفد", "فاصل", "سلّف", "قسّط",
        "أجّل", "واصل", "بطّل", "تعوّد", "حسّن", "دعّم", "سند", "خذل",
        "دلّع", "عطف", "أطعم", "لبّس", "حمّم", "أكّل", "شرّب", "ونّس",
        "ضعّف", "وسّع", "ضيّق", "نوّر", "عتّم", "فتّح", "قفّل", "غلّق",
        "كركب", "وسّخ", "عقّم", "طهّر", "صالح", "عاتب", "وبّخ", "وشوش",
        "صمت", "سكّت", "ضحّك", "دقّق"
    )
    private val hollowRoots = listOf(
        "قام", "نام", "جاب", "باع", "فاز", "خاف", "شاف", "صار",
        "قال", "غاب", "بان", "قاس", "صاح", "عاش", "زاد", "طال",
        "ذاب", "سال", "فاض", "زار", "صام", "أراد", "عاد", "ساق",
        "طار", "مال", "ضاق", "حار", "جار", "حام", "صان", "أصاب",
        "حاز", "أجاب", "استجاب", "أطال", "تاب", "أقام", "خاب", "طاب",
        "شاب", "أضاع", "هان", "لان", "دار", "ثار", "هاج", "فاح",
        "تاه", "استراح", "نال", "خاط", "أزال", "انحاز", "استفاد", "زاغ", "فاق", "هاب", "عاب", "زاح", "ساح", "غار", "انضاف",
        "داس", "غاظ", "طاف", "غاص", "خان", "احتار", "عاف", "أضاف",
        "صاع", "قاد", "سار",
        "ساب", "باس", "لام", "عام", "اشتاق", "اعتاد",
        "انهار", "استقال", "احتال", "بات",
        "شاخ", "انباع", "اتقال"
    )
    private val finalWeakRoots = listOf(
        "مشى", "جرى", "صحى", "أعطى", "ودّى", "اشترى", "انتهى", "بغى",
        "تمنى", "بكى", "بقى", "حكى", "نادى", "أنهى", "طفّى", "عدى",
        "اختفى", "رمى", "بنى", "كوى", "طوى", "لقى", "اشتكى", "استحى",
        "تعافى", "استوى", "انطفى", "كفى", "اعتنى", "رعى", "التقى", "نوى",
        "سوى", "ألغى", "تخطى", "احتمى", "آذى", "حمى", "انحنى", "استلقى",
        "صلى", "عزّى", "دعا", "ارتدى", "طلى", "عبّى", "دفى", "غطى",
        "خبّى", "أخفى", "تهجّى", "تأنّى", "اهتدى", "استغنى", "اكتفى", "اعتدى",
        "ابتلى", "تخلّى", "تحلّى", "تسلّى", "تمشّى", "تغدّى", "تعشّى", "تصدّى",
        "تولّى", "تناسى", "تلاقى", "تدلّى", "تروّى", "تغنّى", "استدعى", "انتمى",
        "انقضى", "استثنى", "تمادى", "تجنّى", "توارى", "تأذى", "تنامى", "تجلّى",
        "تفادى", "تلافى", "تناهى", "تحاشى", "تراضى", "تسمّى", "ارتقى", "قلى",
        "استوفى", "استعلى", "تقاضى", "ارتضى", "ارتوى", "تغاضى", "تجرّى", "تقهّوى",
        "غثّى", "زكى", "فضى", "محى", "نسى", "شرى", "ثنى", "زوى",
        "نجا", "قضى", "وفى", "قسا", "سما", "برى",
        "خلّى", "رضى", "درى", "عانى", "داوى", "ربّى", "زكّى", "غلّى",
        "لاقى", "عفى", "مضى", "سعى", "غلى", "سقى", "سمّى", "هنّى",
        "واسى", "سلّى", "قوّى", "علّى", "وطّى", "فضّى", "ملّى", "عرّى",
        "بكّى", "صحّى", "مشّى", "هدّى", "وصّى"
    )
    private val doubledRoots = listOf(
        "حب", "حسّ", "ردّ", "مرّ", "شدّ", "فكّ", "قصّ", "عدّ",
        "دقّ", "رنّ", "ذمّ", "جفّ", "خفّ", "عضّ", "هزّ", "صبّ",
        "خطّ", "تمّ", "ضمّ", "لمّ", "لفّ", "ظلّ", "زلّ", "ملّ",
        "قلّ", "حكّ", "شقّ", "هبّ", "دبّ", "كفّ", "حطّ", "بلّ",
        "رشّ", "بثّ", "حثّ", "انحلّ", "انسلّ", "جرّ", "كبّ", "سدّ",
        "شلّ", "هدّ", "زفّ", "نفّ", "فشّ", "كشّ", "زقّ", "طقّ",
        "نطّ", "كحّ", "تفّ",
        "بصّ", "طلّ", "زنّ", "دلّ", "حنّ", "صحّ", "غشّ", "دسّ",
        "بخّ", "صدّ", "مدّ", "فرّ", "سبّ", "رجّ",
        "خضّ", "ذلّ", "جسّ", "ألحّ", "شبّ"
    )
    private val dialectSpecialRoots = listOf(
        "راح"
    )
    private val irregularRoots = listOf(
        "إجا", "جا"
    )
    private val alifHamzaRoots = listOf(
        "ساء", "شاء", "جاء", "أضاء"
    )

    private val soundInEligible = setOf(
        "شرب", "طبخ", "غسل", "لبس", "خلع", "فتح", "قفل", "مسك",
        "ترك", "حط", "شال", "دفع", "حسب", "صرف", "خسر", "درس",
        "قرأ", "كتب", "رفض", "عرف", "فهم", "سمع", "سأل", "طلب",
        "شغل", "هرب", "وقع", "رفع", "سحب", "جذب", "ربط", "قطع",
        "كسر", "صلح", "حفر", "زرع", "جمع", "خلط", "فصل", "مسح",
        "خزن", "حفظ", "فقد", "وجد", "طبع", "أرسل", "بعث", "حذف",
        "ثبت", "عرض", "شرح", "ترجم", "لفظ", "فسد", "فجر", "حجز",
        "ضرب", "جرح", "قتل", "شوي", "عجن", "عصر", "كشف", "ستر",
        "ركب", "حمل", "صبغ", "دفن", "ذبح", "غرس", "قطف", "طحن",
        "سلخ", "حلب", "غرز", "غرق", "خطف", "قهر", "ظلم", "دعس",
        "دهس", "سحق", "طمر", "قصف", "خنق", "حرق", "حبس", "سجن",
        "طعن", "طرد", "رجم", "ركل", "جلد", "خزق", "كتم", "قحم",
        "طمس", "فصم", "قصم", "خرم", "خرق", "ثقب", "ثلم", "شرخ",
        "شلع", "صعق", "لسع", "قرص", "لدغ", "جلط", "شلح", "خمد",
        "خبط", "زنق", "عفس", "دعك", "شفط", "فرج", "حصر", "ذهل",
        "بتر", "فرط", "فرش", "عدم", "حرم", "فرق", "ضغط", "ذكر",
        "رسل", "عمل", "همر", "همك", "غمس", "خرط", "كفأ", "حجب",
        "قشع", "فرد", "قذف", "ضبط", "سرق", "حشر"
    )
    private val hollowInEligible = setOf(
        "باع", "شاف", "قال", "داس", "غاظ", "أضاف", "صاع", "قاد", "سار"
    )
    private val finalWeakInEligible = setOf(
        "حكى", "بنى", "محى", "نسى", "شرى", "ثنى", "زوى", "برى"
    )
    private val doubledInEligible = setOf(
        "شدّ", "فكّ", "شقّ", "كفّ", "جرّ", "كبّ", "سدّ", "شلّ",
        "هدّ"
    )

    // قوائم قبول دالة المفعول به: الأفعال المتعدية المستعملة مع مفعول
    // به مباشر فقط، لكل مجموعة قائمتها. اللازم وما يتعدى بحرف خارجها،
    // مثل ذهب ونام وقال وراح، فلا تخرج ذهبني ونامني وقالني وراحني.
    private val soundObjectEligible = setOf(
        "شرب", "طبخ", "غسل", "لبس", "خلع", "فتح", "قفل", "مسك",
        "ترك", "حط", "شال", "دفع", "حسب", "صرف", "كسب", "خسر",
        "درس", "قرأ", "كتب", "رفض", "عرف", "فهم", "سمع", "سأل",
        "طلب", "شغل", "رفع", "سحب", "جذب", "ربط", "قطع", "كسر",
        "صلح", "حفر", "زرع", "جمع", "خلط", "فصل", "مسح", "خزن",
        "حفظ", "فقد", "وجد", "طبع", "أرسل", "بعث", "حذف", "عرض",
        "شرح", "ترجم", "لفظ", "فجر", "حجز", "ضرب", "جرح", "قتل",
        "عجن", "عصر", "كشف", "ستر", "ركب", "حمل", "صبغ", "دفن",
        "ذبح", "غرس", "قطف", "طحن", "سلخ", "حلب", "غرز", "خطف",
        "قهر", "ظلم", "دعس", "دهس", "سحق", "طمر", "قصف", "خنق",
        "حرق", "حبس", "سجن", "طعن", "طرد", "رجم", "ركل", "جلد",
        "خزق", "كتم", "طمس", "خرق", "ثقب", "شرخ", "شلع", "صعق",
        "لسع", "قرص", "لدغ", "شلح", "خبط", "زنق", "عفس", "دعك",
        "شفط", "حصر", "بتر", "فرط", "فرش", "حرم", "فرق", "ضغط",
        "ذكر", "عمل", "غمس", "خرط", "حجب", "قشع", "فرد", "قذف",
        "ضبط", "سرق", "حشر", "أكل", "نظف", "أخذ", "علّم", "رسم",
        "بدأ", "خلص", "احتاج", "كره", "فضّل", "اختار", "قرر", "وعد",
        "تذكر", "ظن", "طالع", "انتظر", "قابل", "أعاد", "كرر", "أكمل",
        "جهز", "جرب", "استخدم", "أغلق", "عبر", "فات", "أصلح",
        "هدم", "حصد", "فرّق", "وزع", "رتب", "نظم", "نظّف", "كنس",
        "نشر", "ضيّع", "دور", "فتش", "اكتشف", "لاحظ", "راقب", "تابع",
        "راجع", "قارن", "اختبر", "فحص", "وزن", "سجّل", "نسخ", "لصق",
        "استلم", "حوّل", "نقل", "شارك", "ثبت", "نزّل", "حمّل", "وضح",
        "فسر", "نطق", "ناقش", "جادل", "أقنع", "نصح", "حذر", "شكر",
        "مدح", "انتقد", "اعتبر", "توقع", "اعتقد", "صدّق", "كذّب", "تأمل",
        "تخيل", "استوعب", "درّب", "بغض", "أعجب", "نفع", "ضرّ", "فاد",
        "ساعد", "عاون", "خدم", "استقبل", "ودع", "صاحب", "رافق", "تبع",
        "لحق", "سبق", "نافس", "هدد", "حكم", "أمر", "منع", "أجبر",
        "تجاهل", "احترم", "أطاع", "خالف", "سهل", "خطط", "قصد", "استبدل",
        "بدل", "عدل", "صحح", "طور", "أنشأ", "اخترع", "ابتكر", "صنع",
        "فعل", "أدار", "استثمر", "وفر", "ادخر", "أقرض", "سدد", "كلف",
        "استأجر", "امتلك", "ملك", "استعار", "استلف", "وهب", "غادر", "سكن",
        "تجاوز", "اجتاز", "استضاف", "صافح", "عانق", "قبّل", "رفس", "صفع",
        "خدش", "أنقذ", "دافع", "هاجم", "حارب", "قاتل", "حضن", "حلق",
        "تناول", "ذاق", "تذوق", "بلع", "مضغ", "قلي", "شوي", "سلق",
        "خبز", "سكب", "ملأ", "فرغ", "شطف", "جفف", "صفّ", "كدس",
        "رصّ", "دهَن", "زين", "علّق", "فكك", "شبك", "شحن", "فرّغ",
        "عبأ", "ولّع", "أطفأ", "أظهر", "أنار", "أظلم", "صور", "التقط",
        "لوّن", "حلّ", "استنتج", "خمّن", "قيّم", "أنكر", "شهد", "نفض",
        "طرق", "خطب", "طلق", "أنجب", "ولد", "رزق", "أرضع", "ربح",
        "قدّم", "سلّم", "عرّف", "راسل", "أبلغ", "أخبر", "أعلن", "رقع",
        "خيط", "نسج", "أثبت", "قشر", "بشر", "فرم", "خفق", "قلّب",
        "جرّع", "أمّن", "ضمن", "كفل", "حاور", "فاوض", "ساوم", "فصّل",
        "اختصر", "لخّص", "دوّن", "استحضر", "تحمل", "قبض", "أمسك", "تسلق",
        "استكشف", "استرد", "استرجع", "حصل", "اكتسب", "صمم", "برمج", "حدّث",
        "عطّل", "سكّر", "عاين", "تفقد", "أدرك", "ابتلع", "استعمل", "أبدع",
        "تسلم", "أبعد", "أحرز", "أسقط", "تجنب", "أفسد", "كافح", "تدارك",
        "ساند", "تسبب", "جرف", "صفّف", "حرث", "أرشف", "هزم", "صدم",
        "خدع", "كبّس", "نقع", "قلب", "فرك", "قرّب", "بعّد", "زوّد",
        "خبّط", "رزع", "لطش", "نشل", "بلّش", "طنّش", "هزّأ", "ورّط",
        "فضح", "بهذل", "خربش", "نقز", "حسد", "غلب", "زبّط", "كمّل",
        "كلّم", "وقّف", "طلّع", "دخّل", "رجّع", "غيّر", "حرّك", "أكّد",
        "دبّر", "بوّس", "عزّم", "ضيّف", "وحّش", "افتقد", "عشق", "عالج",
        "سامح", "قبل", "شتم", "حظر", "بلّك", "ركّب", "وقّع", "دلق",
        "غرف", "عاقب", "كافأ", "شجّع", "خوّف", "نبّه", "وظّف", "رفد",
        "فاصل", "سلّف", "قسّط", "أجّل", "واصل", "بطّل", "حسّن", "دعّم",
        "سند", "خذل", "دلّع", "أطعم", "لبّس", "حمّم", "أكّل", "شرّب",
        "ونّس", "ضعّف", "وسّع", "ضيّق", "نوّر", "عتّم", "فتّح", "قفّل",
        "غلّق", "كركب", "وسّخ", "عقّم", "طهّر", "صالح", "عاتب", "وبّخ",
        "وشوش", "سكّت", "ضحّك", "دقّق"
    )
    private val hollowObjectEligible = setOf(
        "شاف", "باع", "ساب", "باس", "لام", "زار", "داس", "غاظ",
        "أضاف", "قاد", "ساق", "قاس", "زاد", "صان", "أصاب", "حاز",
        "أجاب", "أطال", "أقام", "أضاع", "نال", "خاط", "أزال", "فاق",
        "هاب", "عاب", "زاح", "خان", "عاف", "أراد"
    )
    private val finalWeakObjectEligible = setOf(
        "خلّى", "رمى", "دعا", "بنى", "سمّى", "هنّى", "واسى", "سلّى",
        "قوّى", "علّى", "وطّى", "فضّى", "ملّى", "عرّى", "بكّى", "صحّى",
        "مشّى", "هدّى", "وصّى", "حكى", "محى", "نسى", "شرى", "ثنى",
        "زوى", "برى", "أعطى", "ودّى", "اشترى", "نادى", "أنهى", "طفّى",
        "عدى", "كوى", "طوى", "لقى", "كفى", "رعى", "نوى", "سوى",
        "ألغى", "تخطى", "آذى", "حمى", "عزّى", "ارتدى", "طلى", "عبّى",
        "دفى", "غطى", "خبّى", "أخفى", "تهجّى", "ابتلى", "تولّى", "تناسى",
        "استدعى", "استثنى", "تفادى", "تلافى", "تحاشى", "ارتقى", "قلى", "استوفى",
        "تقاضى", "ارتضى", "غثّى", "زكى", "فضى", "قضى", "وفى", "عانى",
        "داوى", "ربّى", "زكّى", "غلّى", "لاقى", "سقى"
    )
    private val doubledObjectEligible = setOf(
        "حب", "حسّ", "ردّ", "شدّ", "فكّ", "قصّ", "عدّ", "دقّ",
        "ذمّ", "عضّ", "هزّ", "صبّ", "خطّ", "ضمّ", "لمّ", "لفّ",
        "حكّ", "شقّ", "كفّ", "حطّ", "بلّ", "رشّ", "بثّ", "حثّ",
        "جرّ", "كبّ", "سدّ", "شلّ", "هدّ", "زفّ", "فشّ", "كشّ",
        "زقّ", "دلّ", "غشّ", "دسّ", "بخّ", "صدّ", "مدّ", "سبّ",
        "رجّ", "خضّ", "ذلّ", "جسّ"
    )

    // مجموعات للبحث السريع عن الأصل فقط؛ لا تحتوي على أي تصريفات.
    private val soundRootSet = soundRoots.toSet()
    private val hollowRootSet = hollowRoots.toSet()
    private val finalWeakRootSet = finalWeakRoots.toSet()
    private val doubledRootSet = doubledRoots.toSet()
    private val dialectSpecialRootSet = dialectSpecialRoots.toSet()
    private val irregularRootSet = irregularRoots.toSet()
    private val alifHamzaRootSet = alifHamzaRoots.toSet()

    // 1) الصحيح
    private fun transformSound(verb: String?, slot: String?): List<String> {
        if (verb == null) return soundRoots
        val suffix = suffixFor(slot) ?: return emptyList()
        if (verb !in soundRootSet) return emptyList()
        return listOf(verb + suffix)
    }

    private fun transformSoundIn(verb: String, slot: String?): List<String> {
        if (verb !in soundInEligible) return emptyList()
        val form = if (verb == "شوي") "انشوى" else "ان" + verb
        if (slot == null) return listOf(form)
        val suffix = suffixFor(slot) ?: return emptyList()
        return listOf(form + suffix)
    }

    // 2) الأجوف
    private fun removeHollowAlif(verb: String): String {
        val index = verb.lastIndexOf('ا')
        if (index <= 0 || index == verb.lastIndex) return verb
        return verb.removeRange(index, index + 1)
    }

    private fun transformHollow(verb: String?, slot: String?): List<String> {
        if (verb == null) return hollowRoots
        val suffix = suffixFor(slot) ?: return emptyList()
        if (verb !in hollowRootSet) return emptyList()
        val stem = if (slot == "feminineTa" || slot == "wa") {
            verb
        } else {
            removeHollowAlif(verb)
        }
        return listOf(stem + suffix)
    }

    private fun transformHollowIn(verb: String, slot: String?): List<String> {
        if (verb !in hollowInEligible) return emptyList()
        val form = if (verb == "أضاف") "انضاف" else "ان" + verb
        if (slot == null) return listOf(form)
        val suffix = suffixFor(slot) ?: return emptyList()
        val stem = if (slot == "feminineTa" || slot == "wa") {
            form
        } else {
            removeHollowAlif(form)
        }
        return listOf(stem + suffix)
    }

    // 3) معتل الآخر
    private fun transformFinalWeak(verb: String?, suffix: String?): List<String> {
        if (verb == null) return finalWeakRoots
        if (suffix == null || verb !in finalWeakRootSet) return emptyList()
        if (verb.endsWith('ى')) {
            return listOf(verb.dropLast(1) + suffix)
        }
        if (verb.endsWith('ا')) {
            val stem = verb.dropLast(1)
            return when (suffix) {
                "يت", "يتي", "ينا", "يتوا" -> listOf(stem + suffix)
                "ت", "تي", "نا", "تم" -> listOf(stem + "و" + suffix)
                "وا" -> listOf(stem + suffix)
                else -> emptyList()
            }
        }
        return emptyList()
    }

    private fun transformFinalWeakIn(verb: String, suffix: String?): List<String> {
        if (verb !in finalWeakInEligible) return emptyList()
        val form = "ان" + verb
        if (suffix == null) return listOf(form)
        if (suffix !in finalWeakSuffixes) return emptyList()
        if (!form.endsWith('ى')) return emptyList()
        return listOf(form.dropLast(1) + suffix)
    }

    // 4) المضاعف
    private fun withoutShadda(verb: String): String = verb.replace("ّ", "")

    private fun transformDoubledForm(verb: String, slot: String?): List<String> {
        if (suffixFor(slot) == null) return emptyList()
        val plain = withoutShadda(verb)
        val last = plain.lastOrNull()?.toString() ?: ""
        val doubled = plain + last
        return when (slot) {
            "ta" -> listOf(doubled + "ت", plain + "يت")
            "feminineTi" -> listOf(plain + "يتي")
            "feminineTa" -> listOf(verb + "ت")
            "na" -> listOf(doubled + "نا", verb + "ينا")
            "wa" -> listOf(verb + "وا")
            "tum" -> listOf(doubled + "تم", verb + "يتم")
            "tuwa" -> listOf(plain + "يتوا")
            else -> emptyList()
        }
    }

    private fun transformDoubled(verb: String?, slot: String?): List<String> {
        if (verb == null) return doubledRoots
        if (verb !in doubledRootSet) return emptyList()
        return transformDoubledForm(verb, slot)
    }

    private fun transformDoubledIn(verb: String, slot: String?): List<String> {
        if (verb !in doubledInEligible) return emptyList()
        val form = "ان" + verb
        if (slot == null) return listOf(form)
        return transformDoubledForm(form, slot)
    }

    // 5) الأفعال اللهجية الخاصة
    private fun transformDialectSpecial(verb: String?, slot: String?): List<String> {
        if (verb == null) return dialectSpecialRoots
        val suffix = suffixFor(slot) ?: return emptyList()
        if (verb !in dialectSpecialRootSet) return emptyList()
        val stem = if (slot in setOf("ta", "feminineTi", "na", "tum", "tuwa")) {
            "رح"
        } else {
            "راح"
        }
        return listOf(stem + suffix)
    }

    // 6) الأفعال غير المنتظمة
    private fun transformIrregular(verb: String?, slot: String?): List<String> {
        if (verb == null) return irregularRoots
        val suffix = suffixFor(slot) ?: return emptyList()
        if (verb !in irregularRootSet) return emptyList()
        val stem = when (slot) {
            "ta", "feminineTi", "na", "tuwa" -> "جي"
            "feminineTa", "wa" -> "ج"
            else -> return emptyList()
        }
        return listOf(stem + suffix)
    }

    // 7) الأفعال المنتهية بألف وهمزة
    private fun transformAlifHamza(verb: String?, slot: String?): List<String> {
        if (verb == null) return alifHamzaRoots
        if (verb !in alifHamzaRootSet) return emptyList()
        val stem = verb.dropLast(1)
        val derivedStem = verb.dropLast(2) + "ئ"
        val form = when (slot) {
            "ta" -> derivedStem + "ت"
            "feminineTi" -> derivedStem + "تي"
            "na" -> derivedStem + "نا"
            "tum" -> derivedStem + "تم"
            "masculine" -> stem + "ء"
            "feminineTa" -> stem + "ءت"
            "wa" -> stem + "ؤوا"
            else -> return emptyList()
        }
        return listOf(form)
    }

    private fun rootsOf(group: Group): List<String> = when (group) {
        Group.SOUND -> transformSound(null, null)
        Group.HOLLOW -> transformHollow(null, null)
        Group.FINAL_WEAK -> transformFinalWeak(null, null)
        Group.DOUBLED -> transformDoubled(null, null)
        Group.DIALECT_SPECIAL -> transformDialectSpecial(null, null)
        Group.IRREGULAR -> transformIrregular(null, null)
        Group.ALIF_HAMZA -> transformAlifHamza(null, null)
    }

    private fun findGroup(verb: String): Group? =
        Group.values().firstOrNull { verb in rootsOf(it) }

    private fun transformIn(group: Group, verb: String, slot: String?): List<String> =
        when (group) {
            Group.SOUND -> transformSoundIn(verb, slot)
            Group.HOLLOW -> transformHollowIn(verb, slot)
            Group.FINAL_WEAK -> transformFinalWeakIn(verb, slot)
            Group.DOUBLED -> transformDoubledIn(verb, slot)
            Group.DIALECT_SPECIAL,
            Group.IRREGULAR,
            Group.ALIF_HAMZA -> emptyList()
        }

    /** قسم اليمنية: شا + المضارع + ضمير مفعول به، للمعينة فقط، مثل شايقتلني. */
    @JvmStatic
    fun suggestYemeniShaPresentObjectForms(verb: String) =
        suggestDialectPrefixPresentObjectForms("شا", verb)
    /** قسم اليمنية: با + المضارع + ضمير مفعول به، للمعينة فقط، مثل بايقتلني. */
    @JvmStatic
    fun suggestYemeniBaPresentObjectForms(verb: String) =
        suggestDialectPrefixPresentObjectForms("با", verb)
    /** قسم اليمنية: ع + المضارع + ضمير مفعول به، للمعينة فقط، مثل عيقتلني، ولا أنا. */
    @JvmStatic
    fun suggestYemeniAinPresentObjectForms(verb: String) =
        suggestDialectPrefixPresentObjectForms("ع", verb)
    /** قسم الجزائر والمغرب: ك + المضارع + ضمير مفعول به، للمعينة فقط، مثل كيقتلني. */
    @JvmStatic
    fun suggestAlgeriaMoroccoKafPresentObjectForms(verb: String) =
        suggestDialectPrefixPresentObjectForms("ك", verb)
    /** قسم الجزائر والمغرب: غ + المضارع + ضمير مفعول به، للمعينة فقط، مثل غيقتلني. */
    @JvmStatic
    fun suggestAlgeriaMoroccoGhainPresentObjectForms(verb: String) =
        suggestDialectPrefixPresentObjectForms("غ", verb)
    /** قسم مصر والسودان: ه + المضارع + ضمير مفعول به، للمعينة فقط، مثل هيقتلني. */
    @JvmStatic
    fun suggestEgyptSudanHaPresentObjectForms(verb: String) =
        suggestDialectPrefixPresentObjectForms("ه", verb)
    /** قسم الخليج: ح + المضارع + ضمير مفعول به، للمعينة فقط، مثل حيقتلني. */
    @JvmStatic
    fun suggestGulfHaPresentObjectForms(verb: String) =
        suggestDialectPrefixPresentObjectForms("ح", verb)
    /** قسم العراقية: دا + المضارع + ضمير مفعول به، للمعينة فقط، مثل دايقتلني. */
    @JvmStatic
    fun suggestIraqiDaPresentObjectForms(verb: String) =
        suggestDialectPrefixPresentObjectForms("دا", verb)
    /** قسم عام: س فصحى + المضارع + ضمير مفعول به، للمعينة فقط، مثل سيقتلني. */
    @JvmStatic
    fun suggestFushaSeenPresentObjectForms(verb: String) =
        suggestDialectPrefixPresentObjectForms("س", verb)

    // صيغ التفضيل المستعملة، تقبل الضمائر فقط.
    private val comparativeForms = listOf(
        "أحسن", "أجمل", "أفضل",
        "أكبر", "أصغر", "أطول",
        "أقصر", "أسرع", "أبطأ",
        "أقوى", "أضعف", "أغلى",
        "أرخص", "أبعد", "أقرب",
        "أعلى", "أكثر", "أقل",
        "أخف", "أثقل", "أذكى",
        "أشجع", "أطيب", "أنظف",
        "أقدم", "أجدد", "أحب",
        "أشد", "أوسع", "أضيق",
        "أوسخ", "أغبى"
    )

    /** صيغة التفضيل + ضمير فقط، بلا ماضٍ ولا مضارع ولا أمر، مثل أحسنهم وأجملني وأوسخك. والألف المقصورة تتحول إلى ألف قائمة قبل الضمير: أغباك وأذكاك وأغلاك. */
    @JvmStatic
    fun suggestComparativePronounForms(form: String): List<String> {
        if (form !in comparativeForms) return emptyList()
        val base = if (form.endsWith("ى")) form.dropLast(1) + "ا" else form
        val result = LinkedHashSet<String>()
        result.add(form)
        for (pronoun in objectPronouns) {
            result.add(base + pronoun)
        }
        return result.toList()
    }

    /** اقتراحات أثناء الكتابة من كل الدوال والأقسام، مرتبة ومصفاة من التكرار، وبحد أقصى يحدده المستدعي. */
    @JvmStatic
    fun suggestVerbCandidates(prefix: String, limit: Int = 5): List<String> {
        val typed = prefix.trim()
        if (typed.isEmpty() || limit <= 0) return emptyList()

        // فرز التكرار عند الجمع: الصيغة التي لها شكل سابق مطابق
        // تستثنى ولا تكرر، فتبقى وحدها مرة واحدة، مثل سامح ماضياً
        // وأمراً، وتقتل هي وأنت. وما فرّقته الهمزة يبقى وحده،
        // مثل أكتب مضارعاً واكتب أمراً.
        val result = LinkedHashSet<String>()

        fun offer(word: String): Boolean {
            if (word.startsWith(typed)) result.add(word)
            return result.size >= limit
        }
        fun offerPrefixForms(root: String) {
            // الاستدعاء مرتب بأقسام الدول: اليمنية، الجزائر والمغرب،
            // مصر والسودان، الخليج، العراقية، ثم الفصحى.
            for (prefix in listOf(
                "شا", "با", "ع",
                "ك", "غ",
                "ه",
                "ح",
                "دا",
                "س"
            )) {
                if (!typed.startsWith(prefix.first())) continue
                for (word in suggestDialectPrefixPresentForms(prefix, root)) {
                    if (offer(word)) return
                }
                for (word in suggestDialectPrefixPresentObjectForms(prefix, root)) {
                    if (offer(word)) return
                }
            }
            if (typed.startsWith('ب')) {
                for (word in suggestPalestinianShinNegationForms(root)) {
                    if (offer(word)) return
                }
                for (word in suggestPalestinianShinNegationObjectForms(root)) {
                    if (offer(word)) return
                }
            }
            if (typed.startsWith('م')) {
                for (word in suggestMaShinNegationForms(root)) {
                    if (offer(word)) return
                }
                for (word in suggestMaShinNegationObjectForms(root)) {
                    if (offer(word)) return
                }
                for (word in suggestYemeniMaNegationForms(root)) {
                    if (offer(word)) return
                }
                for (word in suggestYemeniMaNegationObjectForms(root)) {
                    if (offer(word)) return
                }
            }
        }


        if (typed.startsWith('أ')) {
            for (form in comparativeForms) {
                for (word in suggestComparativePronounForms(form)) {
                    if (offer(word)) return result.toList()
                }
            }
        }
        for (group in Group.values()) {
            for (root in rootsOf(group)) {
                val words: List<String> = when (group) {
                    Group.ALIF_HAMZA -> {
                        val generated = ArrayList<String>()
                        generated.add(root)
                        for (slot in listOf(
                            "feminineTa", "wa", "ta", "feminineTi", "na", "tum"
                        )) {
                            generated.addAll(transformAlifHamza(root, slot))
                        }
                        generated.addAll(suggestPresentForms(root))
                        generated.addAll(suggestGeneralBaPresentForms(root))
                        generated
                    }
                    Group.HOLLOW -> {
                        val generated = ArrayList<String>()
                        generated.add(root)
                        for (slot in listOf(
                            "feminineTa", "wa", "ta", "feminineTi", "na", "tum", "tuwa"
                        )) {
                            generated.addAll(transformHollow(root, slot))
                        }
                        generated.addAll(suggestInForms(root))
                        generated.addAll(suggestImperativeForms(root))
                        generated.addAll(suggestPresentForms(root))
                        generated.addAll(suggestObjectForms(root))
                        generated.addAll(suggestImperativeObjectForms(root))
                        generated.addAll(suggestPresentObjectForms(root))
                        generated.addAll(suggestGeneralBaPresentForms(root))
                        generated.addAll(suggestGeneralBaPresentObjectForms(root))
                        generated
                    }
                    else -> {
                        val generated = ArrayList<String>()
                        generated.add(root)
                        generated.addAll(suggestVerbForms(root))
                        generated.addAll(suggestPresentForms(root))
                        generated.addAll(suggestObjectForms(root))
                        generated.addAll(suggestImperativeObjectForms(root))
                        generated.addAll(suggestPresentObjectForms(root))
                        generated.addAll(suggestGeneralBaPresentForms(root))
                        generated.addAll(suggestGeneralBaPresentObjectForms(root))
                        generated
                    }
                }

                for (word in words) {
                    if (offer(word)) return result.toList()
                }
                offerPrefixForms(root)
                if (result.size >= limit) return result.toList()
            }
        }
        return result.toList()
    }
}
