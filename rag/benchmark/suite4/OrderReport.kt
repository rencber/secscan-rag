package shop.reports

import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class OrderReport(private val jdbc: JdbcTemplate) {

    @GetMapping("/reports/orders")
    fun orders(@RequestParam status: String): List<Map<String, Any>> {
        val sql = "SELECT id, total FROM orders WHERE status = '$status'"
        return jdbc.queryForList(sql)
    }

    @GetMapping("/reports/ping")
    fun ping(@RequestParam host: String): String {
        val p = Runtime.getRuntime().exec(arrayOf("sh", "-c", "ping -c 1 $host"))
        return p.inputStream.bufferedReader().readText()
    }
}
