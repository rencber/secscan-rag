package com.example.docs;

import java.nio.file.*;
import java.security.Principal;
import java.sql.*;
import javax.sql.DataSource;
import org.springframework.core.io.FileSystemResource;
import org.springframework.core.io.Resource;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
public class DocumentController {
    private final Path root = Paths.get("/srv/docs").toAbsolutePath().normalize();
    private final DataSource ds;

    public DocumentController(DataSource ds) { this.ds = ds; }

    @GetMapping("/docs/{name}")
    public ResponseEntity<Resource> download(@PathVariable String name, Principal principal) throws SQLException {
        Path target = root.resolve(name).normalize();
        if (!target.startsWith(root) || !Files.isRegularFile(target)) {
            return ResponseEntity.badRequest().build();
        }
        String sql = "SELECT 1 FROM doc_acl WHERE owner = ? AND name = ?";
        try (Connection c = ds.getConnection(); PreparedStatement ps = c.prepareStatement(sql)) {
            ps.setString(1, principal.getName());
            ps.setString(2, target.getFileName().toString());
            try (ResultSet rs = ps.executeQuery()) {
                if (!rs.next()) return ResponseEntity.notFound().build();
            }
        }
        return ResponseEntity.ok(new FileSystemResource(target));
    }
}
