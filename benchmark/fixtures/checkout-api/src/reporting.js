export async function listOrdersByStatus(db, status) {
  const query = "select * from orders where status = '" + status + "'";
  return db.raw(query);
}
