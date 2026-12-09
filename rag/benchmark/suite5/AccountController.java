package bank.web;

import bank.model.User;
import bank.repo.UserRepository;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/users")
public class AccountController {
    private final UserRepository repo;

    public AccountController(UserRepository repo) { this.repo = repo; }

    // User has fields: id, email, displayName, passwordHash, role, balance
    @PutMapping("/me")
    public User updateMe(@RequestBody User user, @RequestAttribute("uid") long uid) {
        user.setId(uid);
        return repo.save(user);
    }

    @GetMapping("/lookup")
    public User lookup(@RequestParam String email) {
        return repo.findByEmail(email);
    }
}
