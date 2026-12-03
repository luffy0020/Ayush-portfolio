
const themeButton = document.getElementById('theme');
if (themeButton) themeButton.addEventListener('click', () => document.body.classList.toggle('light'));

const gate = document.getElementById('loginGate');
const form = document.getElementById('loginForm');
const error = document.getElementById('loginError');
const logout = document.getElementById('logout');

// Demo-only front-end login. Credentials are intentionally public and visible on screen.
const DEMO_USERNAME = 'guest';
const DEMO_PASSWORD = 'guest123';
const SESSION_KEY = 'ayushPortfolioDemoLogin';

function showPortfolio() {
  if (gate) gate.classList.add('hidden');
}
function showLogin() {
  if (gate) gate.classList.remove('hidden');
  if (form) form.reset();
}
if (sessionStorage.getItem(SESSION_KEY) === 'yes') showPortfolio();

if (form) {
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const username = document.getElementById('loginUser').value.trim();
    const password = document.getElementById('loginPass').value;
    if (username === DEMO_USERNAME && password === DEMO_PASSWORD) {
      sessionStorage.setItem(SESSION_KEY, 'yes');
      if (error) error.textContent = '';
      showPortfolio();
    } else if (error) {
      error.textContent = 'Incorrect username or password. Use the demo details shown on the right.';
    }
  });
}
if (logout) logout.addEventListener('click', () => {
  sessionStorage.removeItem(SESSION_KEY);
  showLogin();
});
