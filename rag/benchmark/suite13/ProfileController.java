package com.acme.portal.web;

import com.acme.portal.model.Document;
import com.acme.portal.model.User;
import com.acme.portal.repo.DocumentRepository;
import com.acme.portal.repo.UserRepository;
import org.springframework.beans.BeanUtils;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/me")
public class ProfileController {
    private final UserRepository users;
    private final DocumentRepository documents;

    public ProfileController(UserRepository users, DocumentRepository documents) {
        this.users = users;
        this.documents = documents;
    }

    @PutMapping
    public User update(@AuthenticationPrincipal User principal, @RequestBody User changes) {
        User current = users.findById(principal.getId()).orElseThrow();
        BeanUtils.copyProperties(changes, current, "id", "createdAt");
        return users.save(current);
    }

    @GetMapping("/documents/{docId}")
    public Document document(@AuthenticationPrincipal User principal, @PathVariable long docId) {
        return documents.findById(docId).orElseThrow();
    }
}
