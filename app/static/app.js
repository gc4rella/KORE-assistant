const sendBtn = document.getElementById('sendBtn');
const messageEl = document.getElementById('message');
const accountIdEl = document.getElementById('accountId');
const responseEl = document.getElementById('response');

sendBtn.addEventListener('click', async () => {
  const payload = {
    message: messageEl.value,
    account_id: accountIdEl.value || null,
  };

  const res = await fetch('/api/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });

  const data = await res.json();
  responseEl.textContent = data.answer || data.detail || 'No response';
});
