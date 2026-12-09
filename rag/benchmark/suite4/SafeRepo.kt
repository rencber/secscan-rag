// Reviewed: no known vulnerabilities (false-positive control).
package shop.reports

import org.springframework.jdbc.core.JdbcTemplate

class SafeRepo(private val jdbc: JdbcTemplate) {
    fun byStatus(status: String): List<Map<String, Any>> =
        jdbc.queryForList("SELECT id, total FROM orders WHERE status = ?", status)

    fun label(id: Long): String = "Order #$id"
}
