const API_URL = window.env && window.env.API_URL ? window.env.API_URL : '/flask';

document.addEventListener('DOMContentLoaded', () => {
    fetchUsers();
    fetchMessage();

    const form = document.getElementById('userForm');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const name = document.getElementById('name').value;
        const email = document.getElementById('email').value;
        const submitBtn = document.getElementById('submitBtn');

        if (!name || !email) return;

        submitBtn.disabled = true;
        submitBtn.textContent = 'Adding...';

        try {
            const response = await fetch(`${API_URL}/users`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ name, email }),
            });

            if (!response.ok) {
                throw new Error('Failed to add user');
            }

            const newUser = await response.json();
            form.reset();
            fetchUsers(); // Refresh list
        } catch (error) {
            console.error('Error:', error);
            alert('Failed to connect to the backend. Please ensure it is running.');
        } finally {
            submitBtn.disabled = false;
            submitBtn.textContent = 'Add User';
        }
    });
});

async function fetchUsers() {
    const userList = document.getElementById('userList');
    const loading = document.getElementById('loading');

    loading.classList.remove('hidden');
    userList.innerHTML = '';

    try {
        const response = await fetch(`${API_URL}/users`);
        const users = await response.json();

        loading.classList.add('hidden');

        if (users.length === 0) {
            userList.innerHTML = '<li class="user-item" style="justify-content:center; color: var(--text-secondary);">No users found. Add one above!</li>';
            return;
        }

        users.forEach(user => {
            const li = document.createElement('li');
            li.className = 'user-item';
            li.innerHTML = `
                <div class="user-info">
                    <span class="user-name">${escapeHtml(user.name)}</span>
                    <span class="user-email">${escapeHtml(user.email)}</span>
                </div>
            `;
            userList.appendChild(li);
        });
    } catch (error) {
        console.error('Error fetching users:', error);
        loading.textContent = 'Error loading users. Is the backend running?';
    }
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

async function fetchMessage() {
    try {
        const response = await fetch(`${API_URL}/message`);
        const data = await response.json();
        if (data.message) {
            document.getElementById('appMessage').textContent = data.message;
        }
    } catch (error) {
        console.error('Error fetching message:', error);
    }
}
