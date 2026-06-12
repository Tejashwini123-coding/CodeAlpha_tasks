async function translateText() {

    let text = document.getElementById("inputText").value;
    let source = document.getElementById("sourceLang").value;
    let target = document.getElementById("targetLang").value;

    const url = `https://api.mymemory.translated.net/get?q=${encodeURIComponent(text)}&langpair=${source}|${target}`;

    try {
        let response = await fetch(url);
        let data = await response.json();

        document.getElementById("output").innerText =
            data.responseData.translatedText;

    } catch (error) {
        document.getElementById("output").innerText =
            "Translation failed!";
    }
}