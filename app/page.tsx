
"use client";

import { useEffect, useState } from "react";

type Lead = {
  user_id: string;
  score: number;
  campaigns?: string[];
};

export default function Home() {
  const [leads, setLeads] = useState<Lead[]>([]);
  const [selectedCampaign, setSelectedCampaign] = useState(
    "Todas as campanhas"
  );
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function fetchLeads() {
      try {
        const response = await fetch("/api/leads");

        if (!response.ok) {
          throw new Error("Erro ao buscar os leads");
        }

        const data = await response.json();

        setLeads(data.leads ?? data);
      } catch {
        setError("Não foi possível carregar os leads.");
      } finally {
        setLoading(false);
      }
    }

    fetchLeads();
  }, []);

  const campaigns = Array.from(
    new Set(leads.flatMap((lead) => lead.campaigns ?? []))
  );

  const filteredLeads =
    selectedCampaign === "Todas as campanhas"
      ? leads
      : leads.filter((lead) =>
          lead.campaigns?.includes(selectedCampaign)
        );

  /*
   * Corrige apenas a apresentação de caracteres corrompidos.
   * Os valores originais continuam preservados no banco.
   */
  function formatCampaign(campaign: string) {
    return campaign
      .replace(/Ã§/g, "ç")
      .replace(/Ã£/g, "ã")
      .replace(/Ã¡/g, "á")
      .replace(/Ã©/g, "é")
      .replace(/Ãª/g, "ê")
      .replace(/Ã³/g, "ó")
      .replace(/Ã´/g, "ô")
      .replace(/Ãº/g, "ú")
      .replace(/Ã­/g, "í")
      .replace(/Ãµ/g, "õ")
      .replace(/Ã¢/g, "â")
      .replace(/Ã /g, "à")
      .replace(/Ã‡/g, "Ç")
      .replace(/Ã‰/g, "É")
      .replace(/Ã“/g, "Ó")
      .replace(/Ãš/g, "Ú");
  }

  return (
    <main className="lu-app">
      <header className="lu-app__head">
        <div
          style={{
            width: "100%",
            display: "flex",
            justifyContent: "space-between",
            alignItems: "flex-end",
            gap: "40px",
          }}
        >
          {/* Título */}
          <div>
            <div className="lu-kicker lu-kicker--grad">
              LAYER UP • DATA CHALLENGE
            </div>

            <h1 className="lu-app__title">
              Ranking de <span className="lu-grad">Leads</span>
            </h1>

            <p className="lu-lede">
              Leads classificados de acordo com o score de engajamento.
            </p>
          </div>

          {/* Total */}
          <div
            style={{
              marginLeft: "auto",
              textAlign: "right",
              minWidth: "140px",
              flexShrink: 0,
            }}
          >
            <div
              className="lu-kicker"
              style={{
                textAlign: "right",
              }}
            >
              TOTAL
            </div>

            <div
              className="lu-app__title"
              style={{
                marginBottom: "0",
                textAlign: "right",
              }}
            >
              {filteredLeads.length}
            </div>

            <div
              className="lu-lede"
              style={{
                fontSize: "13px",
                textAlign: "right",
              }}
            >
              leads
            </div>
          </div>
        </div>
      </header>

      {!loading && !error && (
        <div className="lu-toolbar">
          <label className="lu-field">
            <span className="lu-label">Campanha</span>

            <select
              className="lu-select"
              value={selectedCampaign}
              onChange={(event) =>
                setSelectedCampaign(event.target.value)
              }
            >
              <option value="Todas as campanhas">
                Todas as campanhas
              </option>

              {campaigns.map((campaign) => (
                <option key={campaign} value={campaign}>
                  {formatCampaign(campaign)}
                </option>
              ))}
            </select>
          </label>

          <button
            className="lu-btn lu-btn--ghost"
            onClick={() =>
              setSelectedCampaign("Todas as campanhas")
            }
          >
            Limpar filtro
          </button>
        </div>
      )}

      {loading && (
        <div className="lu-empty">
          Carregando leads...
        </div>
      )}

      {error && (
        <div className="lu-empty">
          {error}
        </div>
      )}

      {!loading && !error && filteredLeads.length === 0 && (
        <div className="lu-empty">
          Nenhum lead encontrado para esta campanha.
        </div>
      )}

      {!loading && !error && filteredLeads.length > 0 && (
        <div className="lu-table-wrap">
          <table className="lu-table">
            <thead>
              <tr>
                <th>#</th>
                <th>Lead</th>
                <th>Campanhas</th>
                <th className="lu-cell-num">Score</th>
              </tr>
            </thead>

            <tbody>
              {filteredLeads.map((lead, index) => (
                <tr key={lead.user_id}>
                  <td>{index + 1}</td>

                  <td>{lead.user_id}</td>

                  <td>
                    {lead.campaigns &&
                    lead.campaigns.length > 0 ? (
                      <div
                        style={{
                          display: "flex",
                          flexWrap: "wrap",
                          gap: "6px",
                        }}
                      >
                        {lead.campaigns.map((campaign) => (
                          <span
                            key={campaign}
                            className="lu-status-pill progress"
                            style={{
                              marginBottom: 0,
                            }}
                          >
                            {formatCampaign(campaign)}
                          </span>
                        ))}
                      </div>
                    ) : (
                      "—"
                    )}
                  </td>

                  <td className="lu-cell-num lu-cell-num--lead">
                    {lead.score}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </main>
  );
}

