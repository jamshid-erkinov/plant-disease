const RES = (a, b, c) => `<table><tr><th>${a}</th><th>${b}</th></tr><tr><td>${c}</td><td>{base_accuracy:1}%</td></tr><tr><td>EfficientNet-B0</td><td>{accuracy:1}%</td></tr></table>`;
const SITE = "https://github.com/AI-Lab-Makerere/ibean";
const TEXT = {
en: {
  title: "Is the bean leaf healthy?", head: "Is the bean leaf healthy?", plant: "<i>Phaseolus vulgaris</i>, bean", stamp_fine: "HEALTHY", stamp_sick: "SICK", unsure: "I am not sure. Take another photo, closer and in the light.", wrong: "A mistake. It is really: {name}.",
  healthy: "Healthy leaf", healthy_sign: "No signs of the two diseases that I know.", bean_rust: "Bean rust", bean_rust_sign: "A fungus: small brown-orange spots like rust.", angular_leaf_spot: "Angular leaf spot", angular_leaf_spot_sign: "A fungus: brown spots with straight edges, between the veins.",
  line: "EfficientNet-B0. {accuracy}% correct on {test} new photos, {base_accuracy}% by colours alone.",
  notes: [
    ["The problem", "<p>Leaf diseases take a large part of the bean harvest. If the farmer sees them early in a phone photo, the field can still be saved.</p>"],
    ["Data", `<p><a href='${SITE}'>iBean</a>, Makerere AI Lab and NaCRRI, Uganda, 2020, MIT. Photos were taken in the fields with phones, and experts named the disease. {train} for training, {test} for the test. The small photos on this page are from the test.</p>`],
    ["How it works", "<p>EfficientNet-B0 first learned on everyday photos of ImageNet, then I trained it on these leaves. The file is {mb:0} MB.</p>"],
    ["Results", RES("{test} test photos", "Correct", "Only colours") + "<p>The test is small: one photo is almost 1%. So the real number can be a few percent lower or higher.</p>"],
    ["Mistakes and limits", "<ul><li>Only bean leaves and only two diseases. For another plant the answer means nothing.</li><li>A few spots on a green leaf can be missed.</li><li>It does not know other troubles: insects, dryness, lack of food in the soil.</li><li>Before you use chemicals, show the plant to an agronomist.</li><li>Your photo is not stored.</li></ul>"],
  ],
},
ru: {
  title: "Здоров ли лист фасоли?", head: "Здоров ли лист фасоли?", plant: "<i>Phaseolus vulgaris</i>, фасоль", stamp_fine: "ЗДОРОВ", stamp_sick: "БОЛЕН", unsure: "Я не уверен. Снимите ещё раз, ближе и при свете.", wrong: "Ошибка. На самом деле: {name}.",
  healthy: "Здоровый лист", healthy_sign: "Нет признаков двух болезней, которые я знаю.", bean_rust: "Ржавчина", bean_rust_sign: "Грибок: мелкие рыже-бурые пятна, как ржавчина.", angular_leaf_spot: "Угловатая пятнистость", angular_leaf_spot_sign: "Грибок: бурые пятна с прямыми краями, между жилками.",
  line: "EfficientNet-B0. Верно {accuracy}% из {test} новых фото, только по цветам {base_accuracy}%.",
  notes: [
    ["Задача", "<p>Болезни листьев забирают большую часть урожая фасоли. Если фермер рано увидит их на фото с телефона, поле ещё можно спасти.</p>"],
    ["Данные", `<p><a href='${SITE}'>iBean</a>, Makerere AI Lab и NaCRRI, Уганда, 2020, MIT. Фото сделаны телефонами в поле, болезнь назвали специалисты. {train} для обучения, {test} для проверки. Маленькие фото на странице — из проверки.</p>`],
    ["Как это работает", "<p>EfficientNet-B0 сначала училась на обычных фото ImageNet, потом я обучил её на этих листьях. Файл весит {mb:0} МБ.</p>"],
    ["Результаты", RES("{test} фото", "Верно", "Только цвета") + "<p>Проверка маленькая: одно фото — почти 1%. Настоящее число может быть на несколько процентов ниже или выше.</p>"],
    ["Ошибки и границы", "<ul><li>Только листья фасоли и только две болезни. Для другого растения ответ ничего не значит.</li><li>Несколько пятен на зелёном листе можно не заметить.</li><li>Других бед сеть не знает: насекомых, засухи, бедной почвы.</li><li>Прежде чем брать химию, покажите растение агроному.</li><li>Ваше фото не хранится.</li></ul>"],
  ],
},
uz: {
  title: "Loviya bargi sog'lommi?", head: "Loviya bargi sog'lommi?", plant: "<i>Phaseolus vulgaris</i>, loviya", stamp_fine: "SOG'LOM", stamp_sick: "KASAL", unsure: "Ishonchim kam. Yaqinroqdan, yorug'da qayta oling.", wrong: "Xato. Aslida: {name}.",
  healthy: "Sog'lom barg", healthy_sign: "Men biladigan ikki kasallik belgisi yo'q.", bean_rust: "Zang kasalligi", bean_rust_sign: "Zamburug': zangga o'xshash mayda qo'ng'ir dog'lar.", angular_leaf_spot: "Burchakli dog'lanish", angular_leaf_spot_sign: "Zamburug': tomirlar orasida, chetlari to'g'ri jigarrang dog'lar.",
  line: "EfficientNet-B0. {test} ta yangi rasmda {accuracy}% to'g'ri, faqat rangga qarab {base_accuracy}%.",
  notes: [
    ["Muammo", "<p>Barg kasalliklari loviya hosilining katta qismini yeydi. Dehqon ularni telefon rasmida erta ko'rsa, dalani hali qutqarish mumkin.</p>"],
    ["Ma'lumot", `<p><a href='${SITE}'>iBean</a>, Makerere AI Lab va NaCRRI, Uganda, 2020, MIT. Rasmlar dalada telefonda olingan, kasallikni mutaxassislar aytgan. O'rgatishga {train} ta, sinovga {test} ta. Sahifadagi kichik rasmlar sinovdan olingan.</p>`],
    ["Qanday ishlaydi", "<p>EfficientNet-B0 avval ImageNet'dagi oddiy rasmlarda, keyin shu barglarda o'rgatildi. Fayli {mb:0} MB.</p>"],
    ["Natija", RES("{test} ta rasm", "To'g'ri", "Faqat ranglar") + "<p>Sinov kichik: bitta rasm deyarli 1%. Haqiqiy son bir necha foiz past yoki baland bo'lishi mumkin.</p>"],
    ["Xatolar va chegaralar", "<ul><li>Faqat loviya bargi va faqat ikki kasallik. Boshqa o'simlikda javobning ma'nosi yo'q.</li><li>Yashil bargdagi bir-ikki dog'ni ko'rmay qolishi mumkin.</li><li>Boshqa balolarni bilmaydi: hasharot, qurg'oqchilik, kambag'al tuproq.</li><li>Dori sepishdan oldin agronomga ko'rsating.</li><li>Rasmingiz saqlanmaydi.</li></ul>"],
  ],
},
};
