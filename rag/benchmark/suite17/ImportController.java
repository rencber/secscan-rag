package com.acme.catalog.web;

import java.util.ArrayList;
import java.util.List;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import org.w3c.dom.Document;
import org.w3c.dom.NodeList;

@RestController
@RequestMapping("/api/catalog")
public class ImportController {
    private final ProductRepository products;

    public ImportController(ProductRepository products) {
        this.products = products;
    }

    private DocumentBuilder builder() throws Exception {
        DocumentBuilderFactory f = DocumentBuilderFactory.newInstance();
        f.setNamespaceAware(true);
        return f.newDocumentBuilder();
    }

    @PostMapping("/import")
    public List<String> importFeed(@RequestParam("feed") MultipartFile feed) throws Exception {
        Document doc = builder().parse(feed.getInputStream());
        NodeList items = doc.getElementsByTagName("sku");
        List<String> imported = new ArrayList<>();
        for (int i = 0; i < items.getLength(); i++) {
            String sku = items.item(i).getTextContent().trim();
            products.upsert(sku);
            imported.add(sku);
        }
        return imported;
    }
}
