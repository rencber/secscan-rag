package app.web;

import java.util.List;
import java.util.Map;
import org.springframework.http.ResponseEntity;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.web.bind.annotation.*;

@RestController
public class UserController {
    private final JdbcTemplate jdbc;

    public UserController(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    @GetMapping("/users/search")
    public List<Map<String, Object>> search(@RequestParam String name) {
        return jdbc.queryForList("SELECT id, name FROM users WHERE name LIKE '%" + name + "%'");
    }

    @GetMapping("/sso/callback")
    public ResponseEntity<Void> callback(@RequestParam String next) {
        return ResponseEntity.status(302).header("Location", next).build();
    }

    @GetMapping("/users/{id}")
    public Map<String, Object> get(@PathVariable long id) {
        return jdbc.queryForMap("SELECT id, name FROM users WHERE id = ?", id);
    }
}
