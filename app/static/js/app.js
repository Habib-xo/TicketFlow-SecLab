document.getElementById('loginForm').addEventListener('submit', function (event) {
    event.preventDefault();

    fetch('/api/getToken', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            username: document.getElementById('username').value,
            password: document.getElementById('password').value
        })
    })
    .then(async response => {
        const data = await response.json();

        if (!response.ok) {
            document.getElementById('message-box').innerText = data.error;
            return;
        }
        document.getElementById('message-box').innerText = data.msg;
        window.location.href = "/dashboard";
    })
    .catch(console.error);
});