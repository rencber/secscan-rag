package ledger

import java.security.SecureRandom
import java.sql.Connection
import java.util.HexFormat

final case class Transfer(from: Long, to: Long, amount: BigDecimal)

class LedgerService(conn: Connection) {
  private val rng = new SecureRandom()

  def transfer(userId: Long, t: Transfer): Either[String, String] = {
    if (t.amount <= 0 || t.amount.scale > 2) return Left("invalid amount")
    if (t.from == t.to) return Left("same account")
    conn.setAutoCommit(false)
    try {
      val lock = conn.prepareStatement("SELECT owner_id, balance FROM accounts WHERE id = ? FOR UPDATE")
      lock.setLong(1, t.from)
      val rs = lock.executeQuery()
      if (!rs.next() || rs.getLong(1) != userId) { conn.rollback(); return Left("not found") }
      if (BigDecimal(rs.getBigDecimal(2)) < t.amount) { conn.rollback(); return Left("insufficient funds") }
      val debit = conn.prepareStatement("UPDATE accounts SET balance = balance - ? WHERE id = ?")
      debit.setBigDecimal(1, t.amount.bigDecimal); debit.setLong(2, t.from); debit.executeUpdate()
      val credit = conn.prepareStatement("UPDATE accounts SET balance = balance + ? WHERE id = ?")
      credit.setBigDecimal(1, t.amount.bigDecimal); credit.setLong(2, t.to)
      if (credit.executeUpdate() != 1) { conn.rollback(); return Left("unknown destination") }
      val bytes = new Array[Byte](16)
      rng.nextBytes(bytes)
      val ref = HexFormat.of().formatHex(bytes)
      conn.commit()
      Right(ref)
    } catch {
      case e: Exception => conn.rollback(); throw e
    } finally conn.setAutoCommit(true)
  }
}
