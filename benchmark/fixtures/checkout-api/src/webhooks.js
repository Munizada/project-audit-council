export async function handlePaymentWebhook(db, event) {
  if (event.type !== "payment.succeeded") {
    return { ignored: true };
  }

  await db.orders.update({
    where: { id: event.data.orderId },
    data: { status: "paid" }
  });

  return { ok: true };
}
