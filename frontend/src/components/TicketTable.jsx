import React from 'react'

function priorityValue(p){
  if(p === 'P1') return 4
  if(p === 'P2') return 3
  if(p === 'P3') return 2
  if(p === 'P4') return 1
  return 0
}

export default function TicketTable({ tickets }){
  const sorted = [...tickets].sort((a,b)=> priorityValue(b.prioridad) - priorityValue(a.prioridad))

  if(!tickets.length) return <p>No hay tickets analizados aún.</p>

  return (
    <table className="ticket-table">
      <thead>
        <tr>
          <th>Prioridad</th>
          <th>Categoría</th>
          <th>Subcategoría</th>
          <th>Impacto</th>
          <th>Urgencia</th>
          <th>Respuesta sugerida</th>
          <th>Justificación</th>
        </tr>
      </thead>
      <tbody>
        {sorted.map((t, i)=> (
          <tr key={i}>
            <td>{t.prioridad}</td>
            <td>{t.categoria}</td>
            <td>{t.subcategoria}</td>
            <td>{t.impacto}</td>
            <td>{t.urgencia}</td>
            <td>{t.respuesta_sugerida}</td>
            <td>{t.justificacion}</td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}
