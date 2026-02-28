import React, { useState } from 'react'
import TicketForm from './src/components/TicketForm'
import TicketTable from './src/components/TicketTable'

export default function App(){
  const [tickets, setTickets] = useState([])

  return (
    <div className="container">
      <h1>ITSM Ticket Classifier</h1>
      <TicketForm onNewTicket={(t)=> setTickets([t, ...tickets])} />
      <TicketTable tickets={tickets} />
    </div>
  )
}
