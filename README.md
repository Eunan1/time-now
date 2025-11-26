# Precise Time Display

A web application that displays the current time with millisecond precision, synchronized with reliable time servers.

## Features

- **Millisecond Precision**: Displays time down to the nearest millisecond
- **Server Synchronization**: Syncs with WorldTimeAPI for accurate time
- **Real-time Updates**: Smoothly updates using requestAnimationFrame
- **Network Latency Compensation**: Adjusts for network delay when syncing
- **Fallback Support**: Uses local system time if APIs are unavailable
- **Auto Re-sync**: Re-synchronizes every 5 minutes to prevent clock drift
- **Responsive Design**: Beautiful gradient UI that works on all devices

## How to Use

### Option 1: Simple File Open
Simply open `index.html` in your web browser by double-clicking it.

### Option 2: Local Server (Recommended)
Run the included server script:

```bash
python server.py
```

Then open your browser to: http://localhost:8000

### Option 3: Alternative Python Server
If you don't have the server.py file, you can use Python's built-in HTTP server:

```bash
# Python 3
python -m http.server 8000

# Or Python 2
python -m SimpleHTTPServer 8000
```

## Technical Details

- **Time Source**: WorldTimeAPI (https://worldtimeapi.org)
- **Update Rate**: ~60 FPS using requestAnimationFrame
- **Sync Interval**: Every 5 minutes
- **Precision**: Millisecond accuracy with network latency compensation

## Browser Compatibility

Works in all modern browsers:
- Chrome/Edge
- Firefox
- Safari
- Opera

## How It Works

1. On load, the app fetches the current time from WorldTimeAPI
2. Calculates the offset between server time and local system time
3. Compensates for network latency
4. Uses `requestAnimationFrame` to update the display smoothly
5. Re-syncs periodically to maintain accuracy

Enjoy your precise time display! ⏰

