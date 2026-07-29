var markdownpdf = require("markdown-pdf");
var fs = require("fs");

var options = {
  paperFormat: "A5",
  paperBorder: "15mm",
  cssPath: "book_style.css",
  remarkable: {
    html: true,
    breaks: true
  }
};

markdownpdf(options)
  .from("Matrioska_Ouroboros_Edicao_Final.md")
  .to("Matrioska_Ouroboros_Edicao_Final.pdf", function () {
    console.log("PDF gerado com sucesso via API Node (HTML habilitado)!");
  });
