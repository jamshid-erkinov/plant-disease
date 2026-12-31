const sheet = $("#sheet");
photos({
  picture: address => { $("#photo").src = address; },
  wait: text => { sheet.className = "sheet wait"; $("#name").textContent = text; $("#sign").textContent = $("#all").textContent = $("#stamp").textContent = ""; },
  answer({ classes }, example) {
    const [first] = classes, healthy = first.name === "healthy";
    sheet.className = "sheet " + (healthy ? "fine" : "sick");
    $("#stamp").textContent = t(healthy ? "stamp_fine" : "stamp_sick");
    $("#name").textContent = t(first.name);
    $("#sign").textContent = example && example.true !== first.name ? t("wrong", { name: t(example.true) }) : first.score < .6 ? t("unsure") : t(first.name + "_sign");
    $("#all").innerHTML = classes.map(c => `<li>${t(c.name)}<i></i>${num(100 * c.score)}%</li>`).join("");
  },
});
