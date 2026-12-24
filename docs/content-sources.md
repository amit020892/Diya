# भक्ति-पाठ स्रोत, संस्करण और पूर्णता जाँच

Diya में केवल ऐसे पाठ प्रकाशित किए जाते हैं जिनकी संरचना और समाप्ति की जाँच की गई हो। पारम्परिक रचनाओं में वर्तनी, छन्द और कुछ पंक्तियों के पाठांतर हो सकते हैं; किसी एक प्रचलित पाठ को चुनकर उसी संस्करण को पूरा रखा जाता है। अलग-अलग संस्करणों की पंक्तियों को मिलाकर नया पाठ नहीं बनाया जाता।

## हनुमान जी

| पाठ | जाँची गई संरचना | स्रोत / पाठ-टिप्पणी |
|---|---|---|
| हनुमान चालीसा | 2 आरम्भिक दोहे, 40 क्रमांकित चौपाइयाँ, 1 समापन दोहा | प्रचलित देवनागरी पाठ; तुलना: [Detailed Shri Hanuman Chalisa](https://ecology.yoga/wp-content/uploads/2022/02/Detailed-Shri-Hanuman-Chalisa-11p.pdf) और [Sanskrit Documents](https://sanskritdocuments.org/doc_z_otherlang_hindi/chaalisa.pdf)। |
| सुन्दरकाण्ड | 60 प्रसंग; समापन सोरठा/दोहा क्रमांक 60 | [WirelessAlien/Ramcharitmanas](https://github.com/WirelessAlien/Ramcharitmanas) के Unlicense-प्राप्त देवनागरी डेटा पर आधारित। परियोजना README में मूल स्रोत का आभार दिया गया है। |
| बजरंग बाण | 1 आरम्भिक दोहा, 35 चौपाइयाँ (70 पंक्तियाँ), 1 समापन दोहा | प्रचलित पाठ; 2 दोहे + 35 चौपाइयों की संरचना से मिलान: [HinduText](https://www.hindutext.in/chalisa/bajrang-baan)। पाठांतर सम्भव। |
| संकटमोचन हनुमान अष्टक | 8 अष्टक-पद और समापन दोहा | प्रचलित तुलसीदास-परम्परा का पाठ; तुलना: [Sankat Mochan Hanuman Ashtak](https://hanumanashtak.in/assets/pdf/hanuman-ashtak-hindi.pdf)। |
| हनुमान आरती | चुने गए प्रचलित संस्करण के सभी पद और समापन पंक्ति | आरती के पदों में मुद्रित/गायन-परम्परा के अनुसार पाठांतर हैं। संस्करण-भेद का उदाहरण: [Arti Sangrah आधारित पाठ](https://vedicdrishti.in/hi/devotion/aarti-kije-hanuman-lala-ki)। |
| हनुमान मन्त्र संग्रह | तीन अलग, पूर्ण मन्त्र-पाठ | यह छोटा चयनित मन्त्र-संग्रह है, किसी बड़े स्तोत्र/ग्रन्थ का सम्पूर्ण संस्करण होने का दावा नहीं। |

## माँ दुर्गा

| पाठ | जाँची गई संरचना | स्रोत / पाठ-टिप्पणी |
|---|---|---|
| दुर्गा चालीसा | 40 क्रमांकित चौपाइयाँ और समापन प्रार्थना | देवीदास से सम्बद्ध प्रचलित पाठ; तुलना: [Aarti Bhajan](https://aartibhajan.com/chalisa/durga-chalisa/) और [Sanskrit Documents](https://sanskritdocuments.org/doc_z_otherlang_hindi/durga40.html)। |
| जय अम्बे गौरी आरती | चुने गए संस्करण के सभी 13 पद | प्रचलित 13-पद पाठ; तुलना: [Drik Panchang](https://www.drikpanchang.com/lyrics/aarti/ambe-mata/ambe-mata-aarti.html?lang=hi) और [Sanatan Dharm](https://sanatan-dharm.com/ambe-ji-ki-aarti/)। |
| दुर्गा सप्तश्लोकी | सभी 7 क्रमांकित श्लोक | [Sapta Sloki Durga](https://swamivenkatesananda.org/SiteFiles/page_images/PDFs/Sapta_Sloki_Durga.pdf) तथा [Vedic Astrologer](https://www.vedicastrologer.org/mantras/text/DurgaSaptasloki_English.pdf) से संरचना मिलान। |

## प्रकाशन से हटाए गए पाठ

- **सर्वमंगल स्तुति**: पहले संस्करण में कुछ चयनित स्तुतियाँ थीं, पूर्ण स्तोत्र नहीं। इसे ऐप की प्रकाशित सूची से हटाया गया है। पूर्ण, स्रोत-सत्यापित पाठ मिलने तक वापस नहीं जोड़ा जाएगा।
- रामचरितमानस, भगवद्गीता और शिवपुराण के अधूरे परिचय/नमूने प्रकाशित पुस्तक-संग्रह का हिस्सा नहीं हैं।

## स्वचालित जाँच

हर Android build से पहले `scripts/validate-devotional-content.py` चलता है। यह JSON संरचना, अद्वितीय IDs, खाली पाठ, literal `\\n`, क्रमांकित पदों की निरन्तरता, अपेक्षित पद-संख्या और प्रमुख आरम्भ/समापन पंक्तियों की जाँच करता है। यह स्वचालित जाँच मानवीय शास्त्रीय/पाठ-समीक्षा का विकल्प नहीं है; नए संस्करण के लिए स्रोत और संस्करण-टिप्पणी भी अपडेट करना आवश्यक है।
