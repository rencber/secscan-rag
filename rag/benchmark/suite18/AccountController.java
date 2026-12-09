package com.acme.portal.web;

import com.acme.portal.domain.Account;
import com.acme.portal.domain.AccountRepository;
import com.acme.portal.security.PortalUser;
import org.springframework.beans.BeanUtils;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/accounts")
public class AccountController {
    private final AccountRepository accounts;

    public AccountController(AccountRepository accounts) {
        this.accounts = accounts;
    }

    @GetMapping("/{id}")
    public AccountView show(@PathVariable long id, @AuthenticationPrincipal PortalUser me) {
        Account acct = accounts.findById(id).orElseThrow(NotFound::new);
        return AccountView.of(acct);
    }

    @PutMapping("/me")
    public AccountView update(@RequestBody Account patch, @AuthenticationPrincipal PortalUser me) {
        Account acct = accounts.findById(me.getAccountId()).orElseThrow(NotFound::new);
        BeanUtils.copyProperties(patch, acct, "id", "createdAt");
        return AccountView.of(accounts.save(acct));
    }

    @DeleteMapping("/me")
    public void close(@AuthenticationPrincipal PortalUser me) {
        accounts.deleteById(me.getAccountId());
    }
}
