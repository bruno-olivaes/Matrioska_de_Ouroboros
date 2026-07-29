exports.header = null;
exports.footer = {
    height: "1.5cm",
    contents: function(pageNum, numPages) {
        if (pageNum === 1) return "";
        var displayPage = pageNum + 1;
        return "<div style='text-align: center; font-family: Georgia; font-size: 11px;'>" + displayPage + "</div>";
    }
};
