var markdownpdf = require("markdown-pdf");
var fs = require("fs");

var options = {
  paperFormat: "A4",
  paperBorder: "20mm",
  remarkable: {
    html: true,
    breaks: true
  }
};

markdownpdf(options)
  .from("Zenodo_Paper_Ouroboros_PTBR.md")
  .to("Zenodo_Paper_Ouroboros_PTBR.pdf", function () {
    console.log("PDF Acadêmico PT-BR gerado com sucesso via Node!");
  });
