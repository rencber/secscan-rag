package com.example.auth

import java.security.MessageDigest
import java.security.SecureRandom
import java.sql.Timestamp
import java.time.Instant
import java.util.Base64
import javax.sql.DataSource
import org.mindrot.jbcrypt.BCrypt

class SessionService(private val ds: DataSource) {
    private val rng = SecureRandom()

    fun login(email: String, password: String): String? {
        ds.connection.use { conn ->
            conn.prepareStatement("SELECT id, password_hash FROM users WHERE email = ?").use { ps ->
                ps.setString(1, email)
                ps.executeQuery().use { rs ->
                    if (!rs.next()) return null
                    if (!BCrypt.checkpw(password, rs.getString("password_hash"))) return null
                    val bytes = ByteArray(32).also { rng.nextBytes(it) }
                    val token = Base64.getUrlEncoder().withoutPadding().encodeToString(bytes)
                    conn.prepareStatement(
                        "INSERT INTO sessions (token_hash, user_id, expires_at) VALUES (?, ?, ?)"
                    ).use { ins ->
                        ins.setString(1, sha256Hex(token))
                        ins.setLong(2, rs.getLong("id"))
                        ins.setTimestamp(3, Timestamp.from(Instant.now().plusSeconds(3600)))
                        ins.executeUpdate()
                    }
                    return token
                }
            }
        }
    }

    private fun sha256Hex(s: String): String =
        MessageDigest.getInstance("SHA-256").digest(s.toByteArray()).joinToString("") { "%02x".format(it) }
}
