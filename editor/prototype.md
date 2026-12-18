# Interactive prototypes across devices

[All examples](../README.md) / [Editor and prototypes](README.md) · **Creates files**

## Prompt

> Build a two-screen RSVP demo for iPhone, Android and desktop. Let me toggle my attendance and review the choice.

## What to verify

Start each prototype on the board. Toggle attendance, review and go back. The first screen must be visible before scripts run. State is local and resets on restart.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`discover`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#discover)

```json
{
  "types": [
    "html"
  ]
}
```

### 2. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "RSVP prototype",
  "operations": [
    {
      "op": "add",
      "type": "html",
      "props": {
        "frame": "iphone",
        "text": "iphone",
        "x": 0,
        "y": 0,
        "html": "<!doctype html><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><style>body{font:18px system-ui;padding:7%;color:#232745}button{display:block;margin-top:2rem;padding:1rem;background:#503ac5;color:white;border:0;border-radius:12px}</style><main><h1>Design meetup</h1><label><input id=\"yes\" type=\"checkbox\"> I will attend</label><button>Review</button></main><section hidden><h1>Your RSVP</h1><output></output><button>Back</button></section><script>const q=s=>document.querySelector(s);q('main button').onclick=()=>{q('output').textContent=q('#yes').checked?'Attending':'Declined';q('main').hidden=true;q('section').hidden=false};q('section button').onclick=()=>{q('section').hidden=true;q('main').hidden=false}</script>"
      }
    },
    {
      "op": "add",
      "type": "html",
      "props": {
        "frame": "android",
        "text": "android",
        "x": 500,
        "y": 0,
        "html": "<!doctype html><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><style>body{font:18px system-ui;padding:7%;color:#232745}button{display:block;margin-top:2rem;padding:1rem;background:#503ac5;color:white;border:0;border-radius:12px}</style><main><h1>Design meetup</h1><label><input id=\"yes\" type=\"checkbox\"> I will attend</label><button>Review</button></main><section hidden><h1>Your RSVP</h1><output></output><button>Back</button></section><script>const q=s=>document.querySelector(s);q('main button').onclick=()=>{q('output').textContent=q('#yes').checked?'Attending':'Declined';q('main').hidden=true;q('section').hidden=false};q('section button').onclick=()=>{q('section').hidden=true;q('main').hidden=false}</script>"
      }
    },
    {
      "op": "add",
      "type": "html",
      "props": {
        "frame": "desktop",
        "text": "desktop",
        "x": 1000,
        "y": 0,
        "html": "<!doctype html><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><style>body{font:18px system-ui;padding:7%;color:#232745}button{display:block;margin-top:2rem;padding:1rem;background:#503ac5;color:white;border:0;border-radius:12px}</style><main><h1>Design meetup</h1><label><input id=\"yes\" type=\"checkbox\"> I will attend</label><button>Review</button></main><section hidden><h1>Your RSVP</h1><output></output><button>Back</button></section><script>const q=s=>document.querySelector(s);q('main button').onclick=()=>{q('output').textContent=q('#yes').checked?'Attending':'Declined';q('main').hidden=true;q('section').hidden=false};q('section button').onclick=()=>{q('section').hidden=true;q('main').hidden=false}</script>"
      }
    }
  ]
}
```

### 3. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "BOARD_ID",
  "detail": "full"
}
```

Next → [Move a background behind a diagram](layers.md)
