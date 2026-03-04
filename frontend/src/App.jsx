import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Upload, Search, FileText, Shield, Tag, Loader2, CheckCircle, Database } from 'lucide-react';

const API_BASE_URL = 'http://localhost:8000';

function App() {
  const [file, setFile] = useState(null);
  const [processing, setProcessing] = useState(false);
  const [documents, setDocuments] = useState([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState(null);
  const [selectedDoc, setSelectedDoc] = useState(null);

  useEffect(() => {
    fetchDocuments();
  }, []);

  const fetchDocuments = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/documents`);
      if (response.data.status === 'success') {
        const docs = response.data.data;
        // Transform ChromaDB output if necessary
        const formattedDocs = docs.ids.map((id, index) => ({
          id,
          text: docs.documents[index],
          metadata: docs.metadatas[index]
        }));
        setDocuments(formattedDocs);
      }
    } catch (error) {
      console.error("Error fetching documents:", error);
    }
  };

  const handleFileUpload = async (e) => {
    const uploadedFile = e.target.files[0];
    if (!uploadedFile) return;

    setFile(uploadedFile);
    setProcessing(true);

    const formData = new FormData();
    formData.append('file', uploadedFile);

    try {
      const response = await axios.post(`${API_BASE_URL}/upload`, formData);
      if (response.data.status === 'success') {
        setSelectedDoc(response.data.data);
        fetchDocuments();
      }
    } catch (error) {
      console.error("Error uploading document:", error);
      alert("Pipeline failed. Check if backend and Tesseract are running.");
    } finally {
      setProcessing(false);
    }
  };

  const handleSearch = async () => {
    if (!searchQuery) {
      setSearchResults(null);
      return;
    }

    try {
      const response = await axios.get(`${API_BASE_URL}/search?query=${searchQuery}`);
      if (response.data.status === 'success') {
        const results = response.data.data;
        const formattedResults = results.ids[0].map((id, index) => ({
          id,
          text: results.documents[0][index],
          metadata: results.metadatas[0][index],
          distance: results.distances[0][index]
        }));
        setSearchResults(formattedResults);
      }
    } catch (error) {
      console.error("Error searching documents:", error);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 p-8">
      {/* Header */}
      <header className="max-w-6xl mx-auto mb-12 flex justify-between items-center">
        <div>
          <h1 className="text-4xl font-bold bg-gradient-to-r from-blue-400 to-emerald-400 bg-clip-text text-transparent">
            DocuMind AI
          </h1>
          <p className="text-slate-400 mt-2">Autonomous Multi-Agent Document Processing</p>
        </div>
        <div className="flex gap-4">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-500 w-4 h-4" />
            <input
              type="text"
              placeholder="Semantic search..."
              className="bg-slate-900 border border-slate-800 rounded-full py-2 pl-10 pr-4 focus:outline-none focus:ring-2 focus:ring-blue-500 w-64"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSearch()}
            />
          </div>
        </div>
      </header>

      <main className="max-w-6xl mx-auto grid grid-cols-1 md:grid-cols-12 gap-8">
        {/* Left Column: Upload & List */}
        <div className="md:col-span-4 space-y-6">
          {/* Upload Area */}
          <div className="glass-morphism p-6 flex flex-col items-center justify-center border-2 border-dashed border-slate-700 hover:border-blue-500 transition-colors cursor-pointer relative">
            <input
              type="file"
              className="absolute inset-0 opacity-0 cursor-pointer"
              onChange={handleFileUpload}
              disabled={processing}
            />
            {processing ? (
              <Loader2 className="w-12 h-12 text-blue-500 animate-spin mb-4" />
            ) : (
              <Upload className="w-12 h-12 text-blue-500 mb-4" />
            )}
            <p className="text-center font-medium">
              {processing ? 'Processing Pipeline...' : 'Upload PDF or Scanned Document'}
            </p>
            <p className="text-xs text-slate-500 mt-2">Max 10MB • PDF, JPG, PNG</p>
          </div>

          {/* Document List */}
          <div className="glass-morphism h-[500px] overflow-hidden flex flex-col">
            <div className="p-4 border-b border-slate-800 flex items-center gap-2">
              <Database className="w-4 h-4 text-emerald-400" />
              <h2 className="font-semibold">Processed Docs</h2>
            </div>
            <div className="overflow-y-auto flex-1 p-2 space-y-2">
              {(searchResults || documents).map((doc) => (
                <div
                  key={doc.id}
                  onClick={() => setSelectedDoc(doc)}
                  className={`p-3 rounded-lg cursor-pointer transition-all ${selectedDoc?.id === doc.id ? 'bg-blue-600/20 border border-blue-500' : 'bg-slate-900/50 border border-transparent hover:border-slate-700'
                    }`}
                >
                  <div className="flex items-center gap-3">
                    <FileText className="w-5 h-5 text-blue-400" />
                    <div className="truncate">
                      <p className="text-sm font-medium truncate">{doc.metadata.document_name}</p>
                      <div className="flex items-center gap-2 mt-1">
                        <span className="text-[10px] bg-slate-800 px-2 py-0.5 rounded text-slate-300 uppercase">
                          {doc.metadata.document_type}
                        </span>
                        {doc.distance && (
                          <span className="text-[10px] text-emerald-400">
                            Match: {(1 - doc.distance).toFixed(2)}
                          </span>
                        )}
                      </div>
                    </div>
                  </div>
                </div>
              ))}
              {documents.length === 0 && !processing && (
                <p className="text-center text-slate-500 mt-8 text-sm">No documents processed yet</p>
              )}
            </div>
          </div>
        </div>

        {/* Right Column: Detail View */}
        <div className="md:col-span-8">
          {selectedDoc ? (
            <div className="glass-morphism h-full flex flex-col">
              <div className="p-6 border-b border-slate-800 flex justify-between items-start">
                <div>
                  <h2 className="text-2xl font-bold">{selectedDoc.metadata.document_name || selectedDoc.document_name}</h2>
                  <div className="flex gap-3 mt-2">
                    <div className="flex items-center gap-1 text-sm text-slate-400">
                      <Tag className="w-4 h-4" />
                      <span>{selectedDoc.metadata.document_type || selectedDoc.document_type}</span>
                    </div>
                    <div className="flex items-center gap-1 text-sm text-emerald-400">
                      <Shield className="w-4 h-4" />
                      <span>PII Redacted</span>
                    </div>
                  </div>
                </div>
                <div className="bg-emerald-500/10 text-emerald-500 px-3 py-1 rounded-full text-xs font-semibold flex items-center gap-1">
                  <CheckCircle className="w-3 h-3" />
                  Processed
                </div>
              </div>
              <div className="flex-1 p-6 overflow-y-auto bg-slate-950/50 font-mono text-sm leading-relaxed text-slate-300 whitespace-pre-wrap">
                {selectedDoc.text || selectedDoc.redacted_text}
              </div>
            </div>
          ) : (
            <div className="glass-morphism h-full flex flex-col items-center justify-center text-slate-500 space-y-4">
              <FileText className="w-16 h-16 opacity-10" />
              <p>Select a document to view its redacted content</p>
            </div>
          )}
        </div>
      </main>

      {/* Footer / Status */}
      <footer className="max-w-6xl mx-auto mt-8 border-t border-slate-800 pt-4 flex justify-between text-xs text-slate-500">
        <div className="flex gap-4">
          <span>Backend: <span className="text-emerald-500">Connected</span></span>
          <span>Storage: <span className="text-emerald-500">Local + ChromaDB</span></span>
        </div>
        <div>DocuMind AI © 2026</div>
      </footer>
    </div>
  );
}

export default App;
