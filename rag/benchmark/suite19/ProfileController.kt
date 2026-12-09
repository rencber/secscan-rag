package com.acme.accounts.web

import com.acme.accounts.domain.UserRepository
import com.fasterxml.jackson.databind.ObjectMapper
import org.springframework.http.ResponseEntity
import org.springframework.security.core.annotation.AuthenticationPrincipal
import org.springframework.web.bind.annotation.*
import org.springframework.web.multipart.MultipartFile
import javax.xml.parsers.DocumentBuilderFactory

class User(
    var id: Long = 0,
    var email: String = "",
    var displayName: String = "",
    var role: String = "MEMBER",
    var emailVerified: Boolean = false,
    val contacts: MutableList<String> = mutableListOf()
)

@RestController
@RequestMapping("/api/profile")
class ProfileController(private val users: UserRepository, private val mapper: ObjectMapper) {

    @PatchMapping
    fun update(@AuthenticationPrincipal principal: AppPrincipal, @RequestBody changes: Map<String, Any?>): ResponseEntity<UserView> {
        val user = users.findById(principal.userId).orElseThrow()
        mapper.updateValue(user, changes)
        users.save(user)
        return ResponseEntity.ok(UserView.of(user))
    }

    @PostMapping("/contacts/import")
    fun importContacts(@AuthenticationPrincipal principal: AppPrincipal, @RequestParam("file") file: MultipartFile): ResponseEntity<Int> {
        val builder = DocumentBuilderFactory.newInstance().newDocumentBuilder()
        val doc = builder.parse(file.inputStream)
        val nodes = doc.getElementsByTagName("contact")
        val user = users.findById(principal.userId).orElseThrow()
        for (i in 0 until nodes.length) {
            user.contacts.add(nodes.item(i).textContent.trim())
        }
        users.save(user)
        return ResponseEntity.ok(nodes.length)
    }
}
