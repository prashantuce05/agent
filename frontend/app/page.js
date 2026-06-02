'use client'

import { useState } from 'react'

export default function Home() {

  const [message, setMessage] = useState('')
  const [response, setResponse] = useState(null)

  async function sendMessage() {
    try {
      const res = await fetch('http://localhost:8000/optimize', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          prompt: message
        })
      })

      if (!res.ok) {
        const text = await res.text()
        console.error('Request failed', res.status, text)
        setResponse({ error: true, status: res.status, body: text })
        return
      }

      const data = await res.json()
      setResponse(data)
    } catch (err) {
      console.error('Network or CORS error', err)
      setResponse({ error: true, message: String(err) })
    }
  }

  return (
    <div style={{ padding: 40 }}>

      <h1>Agentic Banking Assistant</h1>

      <textarea
        rows={5}
        cols={60}
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />

      <br />
      <br />

      <button onClick={sendMessage}>
        Optimize Finances
      </button>

      <br />
      <br />

      {response && (
        <pre>
          {JSON.stringify(response, null, 2)}
        </pre>
      )}

    </div>
  )
}