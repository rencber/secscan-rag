package com.acme.billing.imports;

import java.io.InputStream;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import org.w3c.dom.Document;
import org.w3c.dom.NodeList;

@RestController
@RequestMapping("/api/invoices")
public class InvoiceImportController {

    private final InvoiceService invoices;

    public InvoiceImportController(InvoiceService invoices) {
        this.invoices = invoices;
    }

    @PostMapping("/import")
    public ResponseEntity<String> importInvoice(@RequestParam("file") MultipartFile file) throws Exception {
        DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
        factory.setNamespaceAware(true);
        DocumentBuilder builder = factory.newDocumentBuilder();
        try (InputStream in = file.getInputStream()) {
            Document doc = builder.parse(in);
            NodeList lines = doc.getElementsByTagName("line");
            String vendor = doc.getDocumentElement().getAttribute("vendor");
            String ref = invoices.create(vendor, lines.getLength());
            return ResponseEntity.ok(ref);
        }
    }
}
