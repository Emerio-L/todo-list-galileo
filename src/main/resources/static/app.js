'use strict';
const api = '/api/v1/todos';
const labels = { PENDING: 'PENDIENTE', IN_PROGRESS: 'EN PROGRESO', COMPLETED: 'COMPLETADA' };
const typeLabels = { WORK: 'Trabajo', HOME: 'Casa', BUSINESS: 'Negocios' };
const form = document.querySelector('#task-form');
const list = document.querySelector('#task-list');
const message = document.querySelector('#message');
const dialog = document.querySelector('#delete-dialog');
const detailsDialog = document.querySelector('#details-dialog');
let editing = null, deleting = null, busy = false, allTodos = [];
function notify(text, error = false) { message.textContent = text; message.className = error ? 'error' : ''; }
async function request(path = '', options = {}) {
  const response = await fetch(api + path, { ...options, headers: { 'Content-Type': 'application/json' } });
  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(Object.values(body.validationErrors || {}).join('. ') || body.message || `Error HTTP ${response.status}`);
  }
  return response.status === 204 ? null : response.json();
}
function element(tag, text, className) { const node = document.createElement(tag); node.textContent = text; if (className) node.className = className; return node; }
function button(text, handler, className) { const node = element('button', text, className); node.type = 'button'; node.addEventListener('click', handler); return node; }
function reset() { editing = null; form.reset(); document.querySelector('#form-heading').textContent = 'Nueva tarea'; document.querySelector('#save').textContent = 'Crear tarea ＋'; document.querySelector('#cancel').hidden = true; }
function edit(todo) {
  editing = todo.id;
  for (const key of ['title', 'description', 'type', 'status', 'dueDate']) form.elements[key].value = todo[key] || '';
  document.querySelector('#form-heading').textContent = `Editar tarea #${todo.id}`;
  document.querySelector('#save').textContent = 'Guardar cambios';
  document.querySelector('#cancel').hidden = false;
  form.elements.title.focus();
}
function showDetails(todo) {
  document.querySelector('#details-title').textContent = todo.title;
  document.querySelector('#details-description').textContent = todo.description;
  document.querySelector('#details-type').textContent = typeLabels[todo.type] || todo.type;
  document.querySelector('#details-status').textContent = labels[todo.status] || todo.status;
  document.querySelector('#details-due-date').textContent = todo.dueDate || 'Sin fecha límite';
  detailsDialog.showModal();
}
function updateSummary() {
  document.querySelector('#count-total').textContent = allTodos.length;
  document.querySelector('#count-pending').textContent = allTodos.filter(todo => todo.status === 'PENDING').length;
  document.querySelector('#count-progress').textContent = allTodos.filter(todo => todo.status === 'IN_PROGRESS').length;
  document.querySelector('#count-completed').textContent = allTodos.filter(todo => todo.status === 'COMPLETED').length;
}
function render(todos) {
  list.replaceChildren(); document.querySelector('#count').textContent = todos.length; updateSummary();
  if (!todos.length) { const empty = element('div', '', 'empty'); empty.append(element('strong', 'No hay coincidencias'), element('p', 'Prueba otro texto o estado.')); list.append(empty); return; }
  for (const todo of todos) {
    const card = element('article', '', 'task');
    const top = element('div', '', 'task-top'); const badges = element('div', '', 'badges'); badges.append(element('span', labels[todo.status] || todo.status, `badge ${todo.status}`), element('span', typeLabels[todo.type] || todo.type, 'badge type')); top.append(element('span', `#${todo.id}`, 'id'), badges);
    card.append(top, element('h3', todo.title), element('p', todo.description, 'description'), element('p', `Tipo: ${typeLabels[todo.type] || todo.type}`, 'task-type'));
    const date = new Date(todo.createdAt).toLocaleString('es-GT', { dateStyle: 'medium', timeStyle: 'short' });
    card.append(element('p', `Creada: ${date}${todo.dueDate ? ' · Fecha límite: ' + todo.dueDate : ''}`, 'dates'));
    const actions = element('div', '', 'actions'); actions.append(button('Ver detalles', () => showDetails(todo)), button('Editar', () => edit(todo)));
    if (todo.status !== 'COMPLETED') actions.append(button('Completar ✓', () => mutate(() => request(`/${todo.id}/complete`, { method: 'PATCH' }), 'Tarea completada.')));
    actions.append(button('Eliminar', () => { deleting = todo.id; document.querySelector('#delete-title').textContent = todo.title; dialog.showModal(); }, 'danger'));
    card.append(actions); list.append(card);
  }
}
function applyFilters() {
  const term = document.querySelector('#search').value.trim().toLocaleLowerCase();
  const status = document.querySelector('#filter-status').value;
  render(allTodos.filter(todo => (status === 'ALL' || todo.status === status) && (!term || `${todo.title} ${todo.description || ''}`.toLocaleLowerCase().includes(term))));
}
async function load() {
  list.setAttribute('aria-busy', 'true');
  try {
    allTodos = await request(); applyFilters();
  } finally { list.setAttribute('aria-busy', 'false'); }
}
async function mutate(action, success) {
  if (busy) return;
  busy = true;
  document.querySelectorAll('button').forEach(b => b.disabled = true);
  try { await action(); reset(); notify(success); await load(); }
  catch (error) { notify(error.message || 'No se pudo conectar con el servidor.', true); }
  finally { busy = false; document.querySelectorAll('button').forEach(b => b.disabled = false); }
}
form.addEventListener('submit', event => {
  event.preventDefault();
  const title = form.elements.title.value.trim();
  const description = form.elements.description.value.trim();
  const type = form.elements.type.value;
  if (!title) { notify('Escribe un título para la tarea.', true); form.elements.title.focus(); return; }
  if (!description) { notify('Escribe una descripción para la tarea.', true); form.elements.description.focus(); return; }
  if (!type) { notify('Selecciona un tipo para la tarea.', true); form.elements.type.focus(); return; }
  const payload = { title, description, type, status: form.elements.status.value, dueDate: form.elements.dueDate.value || null };
  const id = editing;
  mutate(() => request(id === null ? '' : `/${id}`, { method: id === null ? 'POST' : 'PUT', body: JSON.stringify(payload) }), id === null ? 'Tarea creada.' : 'Cambios guardados.');
});
document.querySelector('#cancel').addEventListener('click', reset);
document.querySelector('#refresh').addEventListener('click', () => load().catch(e => notify(e.message, true)));
document.querySelector('#search').addEventListener('input', applyFilters);
document.querySelector('#filter-status').addEventListener('change', applyFilters);
document.querySelector('#close-details').addEventListener('click', () => detailsDialog.close());
document.querySelector('#keep').addEventListener('click', () => dialog.close());
document.querySelector('#confirm-delete').addEventListener('click', () => { const id = deleting; dialog.close(); mutate(() => request(`/${id}`, { method: 'DELETE' }), 'Tarea eliminada.'); });
load().catch(e => notify(e.message, true));
