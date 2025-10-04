/**
 * TradingView Lightweight Charts Integration
 * Renders candlestick charts with trade markers for backtest visualization
 */

/**
 * Initialize and render a TradingView chart with market data and trade markers
 * @param {string} containerId - ID of the DOM element to render the chart in
 * @param {Array} marketData - Array of OHLCV data points
 * @param {Array} trades - Array of trade execution records
 * @param {Object} options - Chart configuration options
 */
function initTradingViewChart(containerId, marketData, trades, options = {}) {
    const container = document.getElementById(containerId);
    if (!container) {
        console.error(`Container ${containerId} not found`);
        return null;
    }

    // Create chart
    const chart = LightweightCharts.createChart(container, {
        width: container.clientWidth,
        height: options.height || 500,
        layout: {
            background: { color: '#ffffff' },
            textColor: '#333',
        },
        grid: {
            vertLines: { color: '#f0f0f0' },
            horzLines: { color: '#f0f0f0' },
        },
        crosshair: {
            mode: LightweightCharts.CrosshairMode.Normal,
        },
        rightPriceScale: {
            borderColor: '#cccccc',
        },
        timeScale: {
            borderColor: '#cccccc',
            timeVisible: true,
            secondsVisible: false,
        },
    });

    // Add candlestick series
    const candlestickSeries = chart.addCandlestickSeries({
        upColor: '#26a69a',
        downColor: '#ef5350',
        borderVisible: false,
        wickUpColor: '#26a69a',
        wickDownColor: '#ef5350',
    });

    // Convert and set market data
    const formattedData = formatMarketData(marketData);
    candlestickSeries.setData(formattedData);

    // Add trade markers
    if (trades && trades.length > 0) {
        const markers = createTradeMarkers(trades);
        candlestickSeries.setMarkers(markers);
    }

    // Handle responsive resize
    const resizeObserver = new ResizeObserver(entries => {
        if (entries.length === 0 || entries[0].target !== container) {
            return;
        }
        const newRect = entries[0].contentRect;
        chart.applyOptions({ width: newRect.width });
    });
    resizeObserver.observe(container);

    // Fit content to viewport
    chart.timeScale().fitContent();

    return {
        chart,
        candlestickSeries,
        resizeObserver
    };
}

/**
 * Format market data for TradingView chart
 * Converts ISO timestamps to Unix timestamps
 * @param {Array} marketData - Raw market data from API
 * @returns {Array} Formatted data for candlestick series
 */
function formatMarketData(marketData) {
    return marketData.map(bar => {
        // Parse timestamp
        let time;
        if (typeof bar.timestamp === 'string') {
            // ISO 8601 format - convert to Unix timestamp (seconds)
            time = Math.floor(new Date(bar.timestamp).getTime() / 1000);
        } else {
            // Already a timestamp (milliseconds) - convert to seconds
            time = Math.floor(bar.timestamp / 1000);
        }

        return {
            time: time,
            open: parseFloat(bar.open),
            high: parseFloat(bar.high),
            low: parseFloat(bar.low),
            close: parseFloat(bar.close)
        };
    });
}

/**
 * Create trade markers for the chart
 * Buy trades show as green arrows below candles
 * Sell trades show as red arrows above candles
 * @param {Array} trades - Array of trade records
 * @returns {Array} Markers for TradingView chart
 */
function createTradeMarkers(trades) {
    return trades.map(trade => {
        // Parse timestamp
        let time;
        if (typeof trade.timestamp === 'string') {
            time = Math.floor(new Date(trade.timestamp).getTime() / 1000);
        } else {
            time = Math.floor(trade.timestamp / 1000);
        }

        const isBuy = trade.direction === 'BUY';
        const pl = parseFloat(trade.pl || 0);

        // Format P/L for display
        let plText = '';
        if (pl !== 0) {
            plText = pl > 0 ? `+$${pl.toFixed(2)}` : `-$${Math.abs(pl).toFixed(2)}`;
        }

        return {
            time: time,
            position: isBuy ? 'belowBar' : 'aboveBar',
            color: isBuy ? '#26a69a' : '#ef5350',
            shape: isBuy ? 'arrowUp' : 'arrowDown',
            text: isBuy ? `BUY @ $${parseFloat(trade.price).toFixed(2)}` : `SELL @ $${parseFloat(trade.price).toFixed(2)}${plText ? ' ' + plText : ''}`,
            size: 1
        };
    });
}

/**
 * Add a volume series to an existing chart
 * @param {Object} chart - TradingView chart instance
 * @param {Array} marketData - Market data with volume information
 * @returns {Object} Volume series
 */
function addVolumeSeries(chart, marketData) {
    const volumeSeries = chart.addHistogramSeries({
        color: '#26a69a',
        priceFormat: {
            type: 'volume',
        },
        priceScaleId: '',
        scaleMargins: {
            top: 0.8,
            bottom: 0,
        },
    });

    const volumeData = marketData.map(bar => {
        let time;
        if (typeof bar.timestamp === 'string') {
            time = Math.floor(new Date(bar.timestamp).getTime() / 1000);
        } else {
            time = Math.floor(bar.timestamp / 1000);
        }

        return {
            time: time,
            value: parseFloat(bar.volume),
            color: bar.close >= bar.open ? '#26a69a80' : '#ef535080'
        };
    });

    volumeSeries.setData(volumeData);
    return volumeSeries;
}

/**
 * Clean up chart resources
 * @param {Object} chartInstance - Chart instance with resizeObserver
 */
function destroyChart(chartInstance) {
    if (chartInstance) {
        if (chartInstance.resizeObserver) {
            chartInstance.resizeObserver.disconnect();
        }
        if (chartInstance.chart) {
            chartInstance.chart.remove();
        }
    }
}

// Export functions for use in templates
if (typeof window !== 'undefined') {
    window.TradingViewChart = {
        init: initTradingViewChart,
        formatMarketData: formatMarketData,
        createTradeMarkers: createTradeMarkers,
        addVolumeSeries: addVolumeSeries,
        destroy: destroyChart
    };
}
