import React, { useState, useEffect } from 'react';
import Map from './components/Map';
import SitePanel from './components/SitePanel';
import Header from './components/Header';
import './App.css';

function App() {
  const [sites, setSites] = useState([]);
  const [selectedSite, setSelectedSite] = useState(null);
  const [siteData, setSiteData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchSites();
  }, []);

  const fetchSites = async () => {
    try {
      const response = await fetch('http://localhost:8000/sites');
      const data = await response.json();
      setSites(data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching sites:', error);
      setLoading(false);
    }
  };

  const handleSiteSelect = async (siteId) => {
    try {
      setLoading(true);
      const response = await fetch(`http://localhost:8000/site/${siteId}`);
      const data = await response.json();
      setSelectedSite(siteId);
      setSiteData(data);
    } catch (error) {
      console.error('Error fetching site data:', error);
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status) => {
    const colors = {
      blooming: '#10b981',
      pre_bloom: '#f59e0b',
      stable: '#3b82f6',
      senescence: '#ef4444',
      no_vegetation: '#6b7280',
      unknown: '#9ca3af'
    };
    return colors[status] || '#9ca3af';
  };

  return (
    <div className="app">
      <Header />
      <div className="app-container">
        <div className="map-container">
          <Map 
            sites={sites} 
            onSiteSelect={handleSiteSelect}
            selectedSite={selectedSite}
            getStatusColor={getStatusColor}
          />
        </div>
        <div className="panel-container">
          <SitePanel 
            siteData={siteData}
            loading={loading}
            getStatusColor={getStatusColor}
          />
        </div>
      </div>
    </div>
  );
}

export default App;