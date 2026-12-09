package controllers

import javax.inject._
import play.api.libs.json._
import play.api.mvc._
import scala.concurrent.{ExecutionContext, Future}
import services.{Accounts, Ledger}

case class TransferForm(to: String, amount: BigDecimal, memo: Option[String])

object TransferForm {
  implicit val reads: Reads[TransferForm] = Json.reads[TransferForm]
}

@Singleton
class WalletController @Inject() (cc: ControllerComponents, accounts: Accounts, ledger: Ledger)(implicit
    ec: ExecutionContext
) extends AbstractController(cc) {

  def transfer: Action[JsValue] = Action.async(parse.json) { implicit req =>
    req.session.get("uid") match {
      case None => Future.successful(Unauthorized)
      case Some(uid) =>
        req.body.validate[TransferForm].fold(
          errs => Future.successful(BadRequest(JsError.toJson(errs))),
          form =>
            for {
              balance <- accounts.balanceOf(uid)
              result <- if (balance >= form.amount) {
                for {
                  _ <- accounts.adjust(uid, -form.amount)
                  _ <- accounts.adjust(form.to, form.amount)
                  _ <- ledger.record(uid, form.to, form.amount, form.memo)
                } yield Ok(Json.obj("balance" -> (balance - form.amount)))
              } else Future.successful(UnprocessableEntity("insufficient funds"))
            } yield result
        )
    }
  }
}
