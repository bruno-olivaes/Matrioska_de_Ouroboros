var markdownpdf = require("markdown-pdf");
var path = require("path");

var outputFile = process.argv[2] || "miolo_temp.pdf";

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
  .from("miolo.md")
  .to(outputFile, function () {
    console.log("PDF gerado com sucesso: " + outputFile);
  });
