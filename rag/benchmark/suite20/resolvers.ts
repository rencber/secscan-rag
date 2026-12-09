import { GraphQLError } from "graphql";
import { db } from "./db";

interface Ctx {
  user?: { id: string; role: string };
}

function requireUser(ctx: Ctx) {
  if (!ctx.user) throw new GraphQLError("unauthenticated");
  return ctx.user;
}

export const resolvers = {
  Query: {
    me: (_: unknown, __: unknown, ctx: Ctx) =>
      db.user.findUnique({ where: { id: requireUser(ctx).id } }),
    invoice: async (_: unknown, args: { id: string }, ctx: Ctx) => {
      requireUser(ctx);
      const row = await db.invoice.findUnique({ where: { id: args.id }, include: { lines: true } });
      if (!row) throw new GraphQLError("not found");
      return row;
    },
    myInvoices: (_: unknown, __: unknown, ctx: Ctx) =>
      db.invoice.findMany({ where: { ownerId: requireUser(ctx).id }, orderBy: { issuedAt: "desc" } }),
  },
  Mutation: {
    updateProfile: async (_: unknown, args: { input: Record<string, unknown> }, ctx: Ctx) => {
      const user = requireUser(ctx);
      const data = { ...args.input, updatedAt: new Date() };
      return db.user.update({ where: { id: user.id }, data });
    },
  },
};
