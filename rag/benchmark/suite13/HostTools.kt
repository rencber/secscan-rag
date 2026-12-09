package com.acme.ops

import java.sql.Connection
import java.util.concurrent.TimeUnit

class HostTools(private val conn: Connection) {
    private val tools = mapOf(
        "ping" to listOf("/bin/ping", "-c", "3"),
        "dig" to listOf("/usr/bin/dig", "+short")
    )
    private val hostPattern = Regex("^[A-Za-z0-9][A-Za-z0-9.-]{0,252}$")

    fun findServer(name: String): Map<String, Any>? {
        conn.prepareStatement("SELECT id, hostname, region FROM servers WHERE hostname = ?").use { st ->
            st.setString(1, name)
            st.executeQuery().use { rs ->
                if (!rs.next()) return null
                return mapOf("id" to rs.getLong("id"), "hostname" to rs.getString("hostname"), "region" to rs.getString("region"))
            }
        }
    }

    fun diagnose(tool: String, host: String): String {
        val base = tools[tool] ?: throw IllegalArgumentException("unsupported tool")
        require(hostPattern.matches(host)) { "invalid host" }
        val proc = ProcessBuilder(base + host).redirectErrorStream(true).start()
        if (!proc.waitFor(10, TimeUnit.SECONDS)) {
            proc.destroyForcibly()
            return "timeout"
        }
        return proc.inputStream.bufferedReader().readText().take(4000)
    }
}
