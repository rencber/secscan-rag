import { Router, Request, Response } from "express";
import mongoose from "mongoose";
import { requireAuth } from "./auth";

const User = mongoose.model("User", new mongoose.Schema({
  name: String, email: String, role: { type: String, default: "member" },
  emailVerified: Boolean, credit: Number,
}));
const Coupon = mongoose.model("Coupon", new mongoose.Schema({ code: String, amount: Number, maxUses: Number, redeemed: Number }));
const Cart = mongoose.model("Cart", new mongoose.Schema({ userId: String, discount: Number }));

export const router = Router();

router.patch("/me", requireAuth, async (req: Request, res: Response) => {
  const user = await User.findById((req as any).user.id);
  if (!user) return res.sendStatus(404);
  user.set(req.body);
  await user.save();
  res.json({ id: user.id, name: user.name, email: user.email });
});

router.post("/cart/coupon", requireAuth, async (req: Request, res: Response) => {
  const coupon = await Coupon.findOne({ code: String(req.body.code) });
  if (!coupon || (coupon.redeemed ?? 0) >= (coupon.maxUses ?? 0)) {
    return res.status(400).json({ error: "invalid coupon" });
  }
  const cart = await Cart.findOne({ userId: (req as any).user.id });
  if (!cart) return res.sendStatus(404);
  cart.discount = coupon.amount;
  await cart.save();
  coupon.redeemed = (coupon.redeemed ?? 0) + 1;
  await coupon.save();
  res.json({ discount: cart.discount });
});
