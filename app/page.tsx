'use client';

import { useState, useEffect } from 'react';

interface Lead {
  lead_id: string | null;
  email_open: string;
  email_click: string;
  form_submit: string;
  score: string;
}

export default function LeadsPage() {
  const [leads, setLeads] = useState<Lead[]>([]);
  const [campaign, setCampaign] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchLeads();
  }, [campaign]);

  async function fetchLeads() {
    setLoading(true);
    try {
      const url = campaign ? `/api/leads?campaign=${campaign}` : '/api/leads';
      const res = await fetch(url);
      const data = await res.json();
      setLeads(data);
    } catch (error) {
      console.error('Erro ao buscar leads:', error);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="container" style={{ padding: '2rem' }}>
      <h1>Ranking de Leads — Layer Up</h1>
      <p>Leads ordenados por engajamento para priorização do time comercial.</p>

      <div className="form-group" style={{ margin: '1.5rem 0', maxWidth: '300px' }}>
        <label htmlFor="campaign">Filtrar por Campanha</label>
        <input 
          id="campaign"
          type="text" 
          placeholder="Ex: summer_sale"
          value={campaign}
          onChange={(e) => setCampaign(e.target.value)}
          className="input-field"
        />
      </div>

      {loading ? (
        <p>Carregando dados...</p>
      ) : (
        <table className="data-table">
          <thead>
            <tr>
              <th>Lead ID</th>
              <th>Aberturas</th>
              <th>Cliques</th>
              <th>Formulários</th>
              <th>Score</th>
            </tr>
          </thead>
          <tbody>
            {leads.map((lead, index) => (
              <tr key={index}>
                <td>{lead.lead_id || 'N/A'}</td>
                <td>{lead.email_open}</td>
                <td>{lead.email_click}</td>
                <td>{lead.form_submit}</td>
                <td><strong>{lead.score}</strong></td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </main>
  );
}