import { GraphQLError } from "graphql";
import { Repository } from "typeorm";
import { Order } from "./entities/Order";

interface Ctx {
  user?: { id: string; roles: string[] };
  orders: Repository<Order>;
}

function requireUser(ctx: Ctx) {
  if (!ctx.user) {
    throw new GraphQLError("UNAUTHENTICATED");
  }
  return ctx.user;
}

export const orderResolvers = {
  Query: {
    myOrders: async (_: unknown, args: { first?: number }, ctx: Ctx) => {
      const user = requireUser(ctx);
      return ctx.orders.find({
        where: { customerId: user.id },
        take: Math.min(args.first ?? 20, 100),
        order: { createdAt: "DESC" },
      });
    },
    order: async (_: unknown, args: { id: string }, ctx: Ctx) => {
      requireUser(ctx);
      const found = await ctx.orders.findOne({ where: { id: args.id }, relations: ["items", "shippingAddress"] });
      if (!found) throw new GraphQLError("NOT_FOUND");
      return found;
    },
  },
};
