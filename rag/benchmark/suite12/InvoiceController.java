package com.example.billing.web;

import java.util.ArrayList;
import java.util.List;
import javax.xml.parsers.DocumentBuilderFactory;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import org.w3c.dom.Document;
import org.w3c.dom.Element;
import org.w3c.dom.NodeList;

@RestController
@RequestMapping("/api/invoices")
public class InvoiceController {
    private final InvoiceRepository invoices;

    public InvoiceController(InvoiceRepository invoices) { this.invoices = invoices; }

    @GetMapping("/{id}")
    public InvoiceDto get(@PathVariable long id, @AuthenticationPrincipal AppUser user) {
        Invoice inv = invoices.findById(id).orElseThrow(NotFoundException::new);
        return InvoiceDto.from(inv);
    }

    @PostMapping(value = "/import", consumes = "multipart/form-data")
    public List<Long> importXml(@RequestParam("file") MultipartFile file,
                                @AuthenticationPrincipal AppUser user) throws Exception {
        DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
        dbf.setNamespaceAware(true);
        Document doc = dbf.newDocumentBuilder().parse(file.getInputStream());
        NodeList nodes = doc.getElementsByTagName("invoice");
        List<Long> ids = new ArrayList<>();
        for (int i = 0; i < nodes.getLength(); i++) {
            Element e = (Element) nodes.item(i);
            Invoice inv = new Invoice();
            inv.setOwnerId(user.getId());
            inv.setNumber(e.getAttribute("number"));
            inv.setCustomer(e.getTextContent().trim());
            ids.add(invoices.save(inv).getId());
        }
        return ids;
    }
}
