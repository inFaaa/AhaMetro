(() => {
  const link = document.currentScript;
  const here = new URL(location.href);
  const destination = new URL(here.protocol === "file:" ? "index.html" : "./", here);
  destination.search = here.search;
  const language = here.searchParams.get("lang") || link.dataset.language;
  if (language === "en" || language === "zh") destination.searchParams.set("lang", language);
  destination.hash = here.hash === "#ride" ? "try" : (here.hash || link.dataset.section || "");
  if (destination.href !== here.href) location.replace(destination.href);
})();
