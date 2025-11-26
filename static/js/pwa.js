/**
 * PWA Installation and Features
 * Handles install prompts and PWA-specific functionality
 */

let deferredPrompt;
let installButton;

// Listen for beforeinstallprompt event
window.addEventListener('beforeinstallprompt', (e) => {
    console.log('[PWA] Install prompt available');
    // Prevent the default browser install prompt
    e.preventDefault();
    // Store the event for later use
    deferredPrompt = e;

    // Show custom install button if it exists
    installButton = document.getElementById('install-button');
    if (installButton) {
        installButton.style.display = 'block';
        installButton.addEventListener('click', installApp);
    }
});

// Install app function
async function installApp() {
    if (!deferredPrompt) {
        return;
    }

    // Show the install prompt
    deferredPrompt.prompt();

    // Wait for the user's response
    const { outcome } = await deferredPrompt.userChoice;
    console.log(`[PWA] User response: ${outcome}`);

    // Clear the deferred prompt
    deferredPrompt = null;

    // Hide the install button
    if (installButton) {
        installButton.style.display = 'none';
    }
}

// Listen for app installed event
window.addEventListener('appinstalled', () => {
    console.log('[PWA] App installed successfully');
    deferredPrompt = null;

    // Show success message
    if (typeof showFlashMessage === 'function') {
        showFlashMessage('App installed! You can now use GargFit from your home screen.', 'success');
    }
});

// Register service worker
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/static/js/service-worker.js')
            .then(registration => {
                console.log('[PWA] Service Worker registered:', registration.scope);

                // Check for updates
                registration.addEventListener('updatefound', () => {
                    const newWorker = registration.installing;
                    newWorker.addEventListener('statechange', () => {
                        if (newWorker.state === 'installed' && navigator.serviceWorker.controller) {
                            console.log('[PWA] New version available');
                            // Optionally show update notification
                            if (confirm('A new version is available! Reload to update?')) {
                                newWorker.postMessage({ type: 'SKIP_WAITING' });
                                window.location.reload();
                            }
                        }
                    });
                });
            })
            .catch(error => {
                console.error('[PWA] Service Worker registration failed:', error);
            });
    });

    // Handle service worker updates
    let refreshing;
    navigator.serviceWorker.addEventListener('controllerchange', () => {
        if (refreshing) return;
        refreshing = true;
        window.location.reload();
    });
}

// Detect if app is running as PWA
function isPWA() {
    return window.matchMedia('(display-mode: standalone)').matches ||
        window.navigator.standalone === true;
}

// Add PWA class to body if running as installed app
if (isPWA()) {
    document.body.classList.add('pwa-mode');
    console.log('[PWA] Running as installed app');
}

// iOS-specific PWA features
if (navigator.userAgent.match(/iPhone|iPad|iPod/)) {
    // Prevent pull-to-refresh on iOS
    document.body.addEventListener('touchmove', (e) => {
        if (e.target === document.body) {
            e.preventDefault();
        }
    }, { passive: false });

    // Add iOS-specific class
    document.body.classList.add('ios-device');
}
