import React, { useState } from 'react'
import { analyzeTicket } from '../services/api'

export default function TicketForm({ onNewTicket }){
  const [description, setDescription] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  async function handleSubmit(e){
    e.preventDefault()
    setError(null)
    if(!description.trim()){
      setError('Ingrese una descripción')
      return
    }
    setLoading(true)
    try{
      const res = await analyzeTicket({ description })
      onNewTicket(res)
      setDescription('')
    }catch(err){
      setError('Error al analizar el ticket')
      console.error(err)
    }finally{
      setLoading(false)
    }
  }

  return (
    <form className="ticket-form" onSubmit={handleSubmit}>
      <label>Descripción del incidente</label>
      <textarea value={description} onChange={(e)=> setDescription(e.target.value)} rows={5} />
      <div className="actions">
        <button type="submit" disabled={loading}>{loading ? 'Analizando...' : 'Enviar'}</button>
      </div>
      {error && <p className="error">{error}</p>}
    </form>
  )
}
