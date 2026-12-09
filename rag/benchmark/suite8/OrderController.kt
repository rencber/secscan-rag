package com.acme.shop

import org.springframework.http.ResponseEntity
import org.springframework.web.bind.annotation.*
import java.security.Principal

data class LineUpdate(val quantity: Int, val note: String?)

@RestController
@RequestMapping("/api/orders")
class OrderController(
    private val orders: OrderRepository,
    private val catalog: CatalogClient,
) {
    @GetMapping("/{id}")
    fun get(@PathVariable id: Long, principal: Principal): ResponseEntity<Order> {
        val order = orders.findById(id) ?: return ResponseEntity.notFound().build()
        if (order.ownerId != principal.name) return ResponseEntity.status(403).build()
        return ResponseEntity.ok(order)
    }

    @PutMapping("/{id}/lines/{sku}")
    fun updateLine(
        @PathVariable id: Long,
        @PathVariable sku: String,
        @RequestBody body: LineUpdate,
        principal: Principal,
    ): ResponseEntity<Order> {
        val order = orders.findById(id) ?: return ResponseEntity.notFound().build()
        if (order.status != "OPEN") return ResponseEntity.status(409).build()
        val unitCents = catalog.priceOf(sku) ?: return ResponseEntity.badRequest().build()
        order.setLine(sku, body.quantity, unitCents, body.note?.take(200))
        order.totalCents = order.lines.sumOf { it.quantity.toLong() * it.unitCents }
        orders.save(order)
        return ResponseEntity.ok(order)
    }
}
