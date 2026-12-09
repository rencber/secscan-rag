package com.acme.reports;

import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import org.w3c.dom.Document;

@RestController
@RequestMapping("/api/reports")
public class ReportController {
    private final ReportRepository repo;

    public ReportController(ReportRepository repo) { this.repo = repo; }

    @PostMapping("/import")
    public ResponseEntity<String> importReport(@RequestParam("file") MultipartFile file,
                                               @AuthenticationPrincipal AppUser user) throws Exception {
        DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
        DocumentBuilder builder = dbf.newDocumentBuilder();
        Document doc = builder.parse(file.getInputStream());
        String title = doc.getElementsByTagName("title").item(0).getTextContent();
        Report saved = repo.save(new Report(user.getId(), title, doc.getDocumentElement().getTextContent()));
        return ResponseEntity.ok(saved.getId().toString());
    }

    @GetMapping("/{id}")
    public ResponseEntity<Report> get(@PathVariable Long id, @AuthenticationPrincipal AppUser user) {
        return repo.findById(id)
                   .map(ResponseEntity::ok)
                   .orElse(ResponseEntity.notFound().build());
    }
}
