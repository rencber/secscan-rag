package com.acme.reports.web;

import com.acme.reports.ReportService;
import java.io.ByteArrayInputStream;
import javax.xml.parsers.DocumentBuilderFactory;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.w3c.dom.Document;
import org.w3c.dom.NodeList;

@RestController
@RequestMapping("/api/reports")
public class ReportImportController {
    private final ReportService service;

    public ReportImportController(ReportService service) {
        this.service = service;
    }

    @PostMapping(value = "/import", consumes = "application/xml")
    public ResponseEntity<Long> importReport(@RequestBody byte[] body) throws Exception {
        DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
        dbf.setNamespaceAware(true);
        Document doc = dbf.newDocumentBuilder().parse(new ByteArrayInputStream(body));
        String title = doc.getElementsByTagName("title").item(0).getTextContent();
        NodeList rows = doc.getElementsByTagName("row");
        long id = service.create(title.trim());
        for (int i = 0; i < rows.getLength(); i++) {
            service.addRow(id, rows.item(i).getTextContent());
        }
        return ResponseEntity.ok(id);
    }
}
