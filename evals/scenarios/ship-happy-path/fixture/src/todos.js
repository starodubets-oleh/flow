// In-memory todo store. Current behaviour is described in flow-docs/areas/todos.md.
const todos = new Map();
let nextId = 1;

export function createTodo(ownerId, title) {
  const t = (title ?? '').trim();
  if (t.length < 1 || t.length > 200) throw new Error('title must be 1..200 chars');
  const todo = { id: nextId++, ownerId, title: t, done: false, createdAt: Date.now() };
  todos.set(todo.id, todo);
  return todo;
}

export function listTodos(ownerId) {
  return [...todos.values()].filter((t) => t.ownerId === ownerId).sort((a, b) => b.createdAt - a.createdAt);
}

function owned(ownerId, id) {
  const todo = todos.get(id);
  if (!todo || todo.ownerId !== ownerId) throw new Error('not found');
  return todo;
}

export function completeTodo(ownerId, id) {
  owned(ownerId, id).done = true;
}

export function deleteTodo(ownerId, id) {
  owned(ownerId, id);
  todos.delete(id); // permanent: no undo
}
