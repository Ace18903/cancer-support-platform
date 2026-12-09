import { useState, type FormEvent } from 'react'
import Journal from './Journal'
import Support from './Support'

type Appt = { id: number; title: string; starts_at: string }

export default function App() {
  const [token, setToken] = useState('')
  const [items, setItems] = useState<Appt[]>([])
  const [message, setMessage] = useState('')

  async function api(path: string, init: RequestInit = {}, auth = token) {
    const headers = new Headers(init.headers)
    if (auth) headers.set('Authorization', `Bearer ${auth}`)
    const res = await fetch(`/api${path}`, { ...init, headers })
    if (!res.ok) throw new Error('That did not work. Please check and try again.')
    return res.status === 204 ? null : res.json()
  }
  const json = (body: object) => ({ method: 'POST',
    headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
  const load = async (auth = token) => setItems(await api('/appointments', {}, auth))
  const run = (task: () => Promise<unknown>) => {
    setMessage('')
    task().catch((e: Error) => setMessage(e.message))
  }

  function account(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const f = new FormData(e.currentTarget)
    const isNew = (e.nativeEvent as SubmitEvent).submitter?.getAttribute('value') === 'new'
    const email = String(f.get('email')), password = String(f.get('password'))
    run(async () => {
      if (isNew) await api('/register', json({ email, password,
        adult: f.has('adult'), consent: f.has('consent') }))
      const r = await api('/login', { method: 'POST',
        body: new URLSearchParams({ username: email, password }) })
      setToken(r.access_token)
      await load(r.access_token)
    })
  }

  function add(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const form = e.currentTarget, f = new FormData(form)
    run(async () => {
      await api('/appointments', json({ title: f.get('title'),
        starts_at: new Date(String(f.get('when'))).toISOString() }))
      form.reset()
      await load()
    })
  }

  if (!token) return (
    <main>
      <h1>Welcome</h1>
      <p>A quiet place to keep track of your care. Take your time.</p>
      <p role="alert">{message}</p>
      <form onSubmit={account}>
        <label>Email <input name="email" type="email" required /></label>
        <label>Password (12+ characters)
          <input name="password" type="password" minLength={12} required /></label>
        <button value="login">Log in</button>
        <p>New here? Tick both boxes:</p>
        <label><input name="adult" type="checkbox" /> I am 18 or older</label><br />
        <label><input name="consent" type="checkbox" /> I agree to my data being stored</label><br />
                <button value="new" className="quiet">Create account</button>
      </form>
      <Support />
    </main>
  )

  return (
    <main>
      <h1>Your appointments</h1>
      <p role="alert">{message}</p>
      <form onSubmit={add}>
        <label>Title <input name="title" required /></label>
        <label>Date and time <input name="when" type="datetime-local" required /></label>
        <button>Add</button>
      </form>
      {items.length === 0 && <p>Nothing here yet.</p>}
      <ul>{items.map((a) => (
        <li key={a.id}>{a.title}, {new Date(a.starts_at).toLocaleString('en')}{' '}
          <button onClick={() => run(async () => {
            await api(`/appointments/${a.id}`, { method: 'DELETE' })
            await load()
          })}>Remove</button></li>
      ))}</ul>
            <Journal api={api} />
      <button className="quiet" onClick={() => { setToken(''); setItems([]) }}>Log out</button>
      <Support />
    </main>
  )
}
