export async function updateOrder(db, requestUser, orderId, patch) {
  return db.orders.update({
    where: { id: orderId },
    data: patch
  });
}
