package com.acme.audit

import io.micronaut.http.HttpResponse
import io.micronaut.http.annotation.Controller
import io.micronaut.http.annotation.Get
import io.micronaut.http.annotation.Post
import io.micronaut.http.annotation.QueryValue
import io.micronaut.security.annotation.Secured
import io.micronaut.security.authentication.Authentication
import java.nio.file.Files
import java.nio.file.Path
import java.security.SecureRandom
import java.util.Base64
import javax.sql.DataSource

@Secured("isAuthenticated()")
@Controller("/audit")
class AuditLogController(private val ds: DataSource) {
    private val root: Path = Path.of("/var/audit").toAbsolutePath().normalize()
    private val rng = SecureRandom()

    @Get("/entries")
    fun entries(auth: Authentication, @QueryValue action: String): List<Map<String, Any>> {
        val sql = "SELECT id, action, at FROM audit WHERE owner = ? AND action = ? ORDER BY at DESC"
        ds.connection.use { c ->
            c.prepareStatement(sql).use { ps ->
                ps.setString(1, auth.name)
                ps.setString(2, action)
                ps.executeQuery().use { rs ->
                    val out = mutableListOf<Map<String, Any>>()
                    while (rs.next()) out += mapOf("id" to rs.getLong("id"), "action" to rs.getString("action"))
                    return out
                }
            }
        }
    }

    @Get("/archive/{name}")
    fun archive(auth: Authentication, name: String): HttpResponse<ByteArray> {
        val userDir = root.resolve(auth.name).normalize()
        val target = userDir.resolve(name).normalize()
        if (!userDir.startsWith(root) || !target.startsWith(userDir) || !Files.isRegularFile(target)) return HttpResponse.notFound()
        return HttpResponse.ok(Files.readAllBytes(target))
    }

    @Post("/share")
    fun share(): Map<String, String> {
        val buf = ByteArray(32).also { rng.nextBytes(it) }
        return mapOf("token" to Base64.getUrlEncoder().withoutPadding().encodeToString(buf))
    }
}
