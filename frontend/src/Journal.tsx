import { useEffect, useState, type FormEvent } from 'react'

type Entry = { id: number; body: string }
type Api = (path: string, init?: RequestInit) => Promise<any>

export default function Journal({ api }: { api: Api }) {
  const [entries, setEntries] = useState<Entry[]>([])
  const [message, setMessage] = useState('')
  const fail = () => setMessage('That did not work. Please try again.')
  const load = () => api('/journal').then(setEntries)

  useEffect(() => { load().catch(fail) }, [])

  function save(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const form = e.currentTarget
    const body = String(new FormData(form).get('body'))
    setMessage('')
    api('/journal', { method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ body }) })
      .then(() => { form.reset(); return load() })
      .catch(fail)
  }

  return (
    <section>
      <h2>Journal</h2>
      <p>Write only if you feel like it.</p>
      <p role="alert">{message}</p>
      <form onSubmit={save}>
        <textarea name="body" rows={4} maxLength={5000} required
          aria-label="Journal entry" style={{ width: '100%' }} />
        <button>Save</button>
      </form>
      {entries.map((x) => (
        <article key={x.id}>
          <p style={{ whiteSpace: 'pre-wrap' }}>{x.body}</p>
          <button onClick={() => api(`/journal/${x.id}`, { method: 'DELETE' })
            .then(load).catch(fail)}>Remove</button>
        </article>
      ))}
    </section>
  )
}
