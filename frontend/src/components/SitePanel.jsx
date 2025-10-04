import React from 'react';
import NDVIChart from './NDVIChart';

const SitePanel = ({ siteData, loading, getStatusColor }) => {
  if (loading) {
    return (
      <div className="site-panel loading">
        <div className="loading-spinner">Loading...</div>
      </div>
    );
  }

  if (!siteData) {
    return (
      <div className="site-panel empty">
        <h2>Welcome to BloomWatch</h2>
        <p>Select a site on the map to view bloom detection data</p>
        <div className="info-box">
          <h3>About BloomWatch</h3>
          <p>This tool uses satellite data (NDVI) to detect flowering events in vegetation.</p>
          <div className="legend">
            <h4>Status Legend:</h4>
            <div className="legend-item">
              <span className="color-dot" style={{backgroundColor: getStatusColor('blooming')}}></span>
              <span>Blooming</span>
            </div>
            <div className="legend-item">
              <span className="color-dot" style={{backgroundColor: getStatusColor('pre_bloom')}}></span>
              <span>Pre-Bloom</span>
            </div>
            <div className="legend-item">
              <span className="color-dot" style={{backgroundColor: getStatusColor('stable')}}></span>
              <span>Stable</span>
            </div>
            <div className="legend-item">
              <span className="color-dot" style={{backgroundColor: getStatusColor('senescence')}}></span>
              <span>Senescence</span>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="site-panel">
      <div className="site-header">
        <h2>{siteData.name}</h2>
        <div 
          className="status-badge"
          style={{backgroundColor: getStatusColor(siteData.bloom_status)}}
        >
          {siteData.bloom_status.replace('_', ' ').toUpperCase()}
        </div>
      </div>

      <div className="site-info">
        <div className="info-grid">
          <div className="info-item">
            <label>Confidence</label>
            <span className="value">{(siteData.confidence * 100).toFixed(1)}%</span>
          </div>
          <div className="info-item">
            <label>Coordinates</label>
            <span className="value">{siteData.lat.toFixed(4)}, {siteData.lng.toFixed(4)}</span>
          </div>
          {siteData.bloom_start && (
            <div className="info-item">
              <label>Bloom Start</label>
              <span className="value">{siteData.bloom_start}</span>
            </div>
          )}
        </div>
      </div>

      <div className="chart-section">
        <h3>NDVI Time Series</h3>
        <NDVIChart 
          dates={siteData.dates} 
          ndviData={siteData.ndvi_data}
          bloomEvents={siteData.bloom_events || []}
        />
      </div>

      {siteData.bloom_events && siteData.bloom_events.length > 0 && (
        <div className="bloom-events">
          <h3>Recent Bloom Events</h3>
          {siteData.bloom_events.slice(-3).map((event, index) => (
            <div key={index} className="event-card">
              <div className="event-dates">
                {event.start_date} to {event.end_date}
              </div>
              <div className="event-stats">
                <span>Peak NDVI: {event.peak_ndvi.toFixed(3)}</span>
                <span>Duration: {event.duration_days} days</span>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default SitePanel;