package com.acme.reports;

import java.io.InputStream;
import java.util.Map;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import org.w3c.dom.Document;

@RestController
@RequestMapping("/api/reports")
public class ReportController {

    @PostMapping("/import")
    public Map<String, Object> importReport(@RequestParam("file") MultipartFile file) throws Exception {
        DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
        DocumentBuilder builder = dbf.newDocumentBuilder();
        try (InputStream in = file.getInputStream()) {
            Document doc = builder.parse(in);
            String title = doc.getElementsByTagName("title").item(0).getTextContent();
            int rows = doc.getElementsByTagName("row").getLength();
            return Map.of("title", title, "rows", rows);
        }
    }

    @PostMapping("/{id}/pdf")
    public Map<String, Object> renderPdf(@PathVariable long id,
                                         @RequestParam(defaultValue = "A4") String paper) throws Exception {
        String src = "/var/reports/" + id + ".html";
        String dst = "/var/reports/" + id + ".pdf";
        Process p = Runtime.getRuntime().exec(new String[]{"sh", "-c",
                "wkhtmltopdf --page-size " + paper + " " + src + " " + dst});
        int code = p.waitFor();
        return Map.of("id", id, "exitCode", code);
    }
}
