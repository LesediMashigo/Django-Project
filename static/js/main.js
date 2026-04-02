// Offline reporting capability
if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/static/js/sw.js').catch(err => {
        console.log('Service worker registration failed');
    });
}

// Store report in localStorage if offline
function saveReportOffline(reportData) {
    let offlineReports = JSON.parse(localStorage.getItem('offlineReports') || '[]');
    offlineReports.push({
        ...reportData,
        timestamp: new Date().toISOString()
    });
    localStorage.setItem('offlineReports', JSON.stringify(offlineReports));
    
    // Show notification
    if ('Notification' in window && Notification.permission === 'granted') {
        new Notification('Report Saved Offline', {
            body: 'Your report will be submitted when you have internet connection.'
        });
    }
}

// Check for unsynced reports on page load
window.addEventListener('load', function() {
    if (navigator.onLine) {
        syncOfflineReports();
    }
});

// Sync offline reports when back online
window.addEventListener('online', function() {
    syncOfflineReports();
});

function syncOfflineReports() {
    const offlineReports = JSON.parse(localStorage.getItem('offlineReports') || '[]');
    if (offlineReports.length > 0) {
        console.log(`Syncing ${offlineReports.length} offline reports...`);
        // In production, this would send to server
        localStorage.removeItem('offlineReports');
    }
}

// Notification permission
if ('Notification' in window && Notification.permission !== 'granted' && Notification.permission !== 'denied') {
    Notification.requestPermission();
}
