// Authentication JavaScript for UtopiaHire

// Check authentication state on page load
async function checkAuthState() {
	try {
		const response = await fetch(`${API_CONFIG.BASE_URL}/api/auth/current_user/`, {
			credentials: 'include'
		});
		const data = await response.json();
		
		if (data.is_authenticated && data.user) {
			updateUIForAuthenticatedUser(data.user);
		} else {
			updateUIForGuestUser();
		}
	} catch (error) {
		console.error('Error checking auth state:', error);
		updateUIForGuestUser();
	}
}

// Update UI when user is authenticated
function updateUIForAuthenticatedUser(user) {
	const userInfo = document.getElementById('user-info');
	const guestActions = document.getElementById('guest-actions');
	const usernameDisplay = document.getElementById('username-display');
	
	if (userInfo && guestActions && usernameDisplay) {
		userInfo.style.display = 'flex';
		guestActions.style.display = 'none';
		usernameDisplay.textContent = user.username;
	}
}

// Update UI when user is a guest
function updateUIForGuestUser() {
	const userInfo = document.getElementById('user-info');
	const guestActions = document.getElementById('guest-actions');
	
	if (userInfo && guestActions) {
		userInfo.style.display = 'none';
		guestActions.style.display = 'flex';
	}
}

// Handle sign out
async function handleSignOut() {
	try {
		const response = await fetch(`${API_CONFIG.BASE_URL}/api/auth/signout/`, {
			method: 'POST',
			credentials: 'include',
			headers: {
				'Content-Type': 'application/json'
			}
		});
		
		if (response.ok) {
			updateUIForGuestUser();
			// Redirect to home page
			window.location.href = 'index.html';
		} else {
			const data = await response.json();
			alert(data.error || 'Sign out failed. Please try again.');
		}
	} catch (error) {
		console.error('Sign out error:', error);
		alert('Sign out failed. Please try again.');
	}
}

// Handle sign up
async function handleSignUp(event) {
	event.preventDefault();
	
	const username = document.getElementById('signup-username').value;
	const email = document.getElementById('signup-email').value;
	const password = document.getElementById('signup-password').value;
	const submitBtn = event.target.querySelector('button[type="submit"]');
	
	// Disable button during submission
	submitBtn.disabled = true;
	submitBtn.innerHTML = '<div class="spinner" style="display: inline-block; margin-right: 8px; width: 16px; height: 16px; border-width: 2px;"></div> Creating Account...';
	
	try {
		const response = await fetch(`${API_CONFIG.BASE_URL}/api/auth/signup/`, {
			method: 'POST',
			credentials: 'include',
			headers: {
				'Content-Type': 'application/json'
			},
			body: JSON.stringify({ username, email, password })
		});
		
		const data = await response.json();
		
		if (response.ok) {
			alert('Account created successfully! Welcome!');
			window.location.href = 'index.html';
		} else {
			alert(data.error || 'Sign up failed. Please try again.');
			submitBtn.disabled = false;
			submitBtn.innerHTML = 'Sign Up';
		}
	} catch (error) {
		console.error('Sign up error:', error);
		alert('Sign up failed. Please try again.');
		submitBtn.disabled = false;
		submitBtn.innerHTML = 'Sign Up';
	}
}

// Handle sign in
async function handleSignIn(event) {
	event.preventDefault();
	
	const username = document.getElementById('signin-username').value;
	const password = document.getElementById('signin-password').value;
	const submitBtn = event.target.querySelector('button[type="submit"]');
	
	// Disable button during submission
	submitBtn.disabled = true;
	submitBtn.innerHTML = '<div class="spinner" style="display: inline-block; margin-right: 8px; width: 16px; height: 16px; border-width: 2px;"></div> Signing In...';
	
	try {
		const response = await fetch(`${API_CONFIG.BASE_URL}/api/auth/signin/`, {
			method: 'POST',
			credentials: 'include',
			headers: {
				'Content-Type': 'application/json'
			},
			body: JSON.stringify({ username, password })
		});
		
		const data = await response.json();
		
		if (response.ok) {
			alert('Welcome back!');
			window.location.href = 'index.html';
		} else {
			alert(data.error || 'Sign in failed. Please check your credentials.');
			submitBtn.disabled = false;
			submitBtn.innerHTML = 'Sign In';
		}
	} catch (error) {
		console.error('Sign in error:', error);
		alert('Sign in failed. Please try again.');
		submitBtn.disabled = false;
		submitBtn.innerHTML = 'Sign In';
	}
}

// Check auth state when DOM is loaded
if (typeof API_CONFIG !== 'undefined') {
	if (document.readyState === 'loading') {
		document.addEventListener('DOMContentLoaded', checkAuthState);
	} else {
		checkAuthState();
	}
}

// Make functions globally available
window.checkAuthState = checkAuthState;
window.handleSignOut = handleSignOut;
window.handleSignUp = handleSignUp;
window.handleSignIn = handleSignIn;

