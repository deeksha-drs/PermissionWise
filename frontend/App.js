import React, { useEffect, useState } from 'react';
import { StatusBar } from 'expo-status-bar';
import {
  ActivityIndicator,
  BackHandler,
  Linking,
  ScrollView,
  StyleSheet,
  Switch,
  Text,
  TextInput,
  TouchableOpacity,
  View,
} from 'react-native';
import { SafeAreaProvider, useSafeAreaInsets } from 'react-native-safe-area-context';
import { toViewModel } from './src/analysis';
import { resolveApiUrl, TIMEOUT_MS } from './src/config';

const API_URL = resolveApiUrl(process.env.EXPO_PUBLIC_API_URL, __DEV__);

const TIPS = [

  'A permission is not automatically proof of misuse. Context matters.',
  'Check whether an app really needs access to your camera or location.',
  'Look for combinations of permissions, not just individual permissions.',
  'PermissionWise links findings to official Android documentation.',
];

const COLORS = {
  background: '#080F1D',
  surface: '#111E31',
  surface2: '#172942',
  border: '#263B57',
  text: '#F5F8FC',
  muted: '#9EADC1',
  cyan: '#48C7F5',
  green: '#43D99A',
  amber: '#FFC66D',
  red: '#FF777D',
};

export default function App() {
  return (
    <SafeAreaProvider>
      <PermissionWise />
    </SafeAreaProvider>
  );
}

function PermissionWise() {
  const insets = useSafeAreaInsets();
  const [tab, setTab] = useState('Home');
  const [permissions, setPermissions] = useState('');
  const [message, setMessage] = useState('');
  const [loading, setLoading] = useState(false);
  const [analysis, setAnalysis] = useState(null);
  const [expanded, setExpanded] = useState({});
  const [tipIndex, setTipIndex] = useState(0);
  const [darkMode, setDarkMode] = useState(true);
  const [search, setSearch] = useState('');
  const [riskFilter, setRiskFilter] = useState('All');

  const c = darkMode ? COLORS : {
    ...COLORS,
    background: '#F3F7FC',
    surface: '#FFFFFF',
    surface2: '#EAF1F8',
    border: '#D8E2EE',
    text: '#142238',
    muted: '#607187',
  };

  useEffect(() => {
    if (!loading) return undefined;
    const timer = setInterval(() => {
      setTipIndex((current) => (current + 1) % TIPS.length);
    }, 3200);
    return () => clearInterval(timer);
  }, [loading]);

  useEffect(() => {
    // Android back returns to Home first; from Home it leaves the app.
    if (tab === 'Home') return undefined;
    const subscription = BackHandler.addEventListener('hardwareBackPress', () => {
      setTab('Home');
      return true;
    });
    return () => subscription.remove();
  }, [tab]);

  const styles = makeStyles(c);

  const runAnalysis = async () => {
    if (!permissions.trim()) {
      setMessage('Enter one or more permission names to test the analysis.');
      return;
    }
    if (loading) return;
    if (!API_URL) {
      setMessage('This build has no secure server address, so analysis is unavailable.');
      return;
    }

    setLoading(true);
    setMessage('');
    setAnalysis(null);
    setExpanded({});
    setTipIndex(0);

    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), TIMEOUT_MS);

    try {
      const permissionList = permissions
        .split(',')
        .map((item) => item.trim().toUpperCase())
        .filter(Boolean);
      const response = await fetch(API_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ permission_list: permissionList }),
        signal: controller.signal,
      });

      const data = await response.json();
      if (!response.ok) {
        throw new Error(typeof data.detail === 'string' ? data.detail : 'Unable to analyse permissions.');
      }
      setAnalysis(data);
    } catch (error) {
      setMessage(error.name === 'AbortError'
        ? 'The server took too long to respond. Please try again.'
        : `Analysis failed: ${error.message}`);
    } finally {
      clearTimeout(timeout);
      setLoading(false);
    }
  };

  const resetAnalysis = () => {
    setAnalysis(null);
    setMessage('');
    setPermissions('');
    setExpanded({});
  };

  const riskColor = (level) => {
    if (level === 'High') return c.red;
    if (level === 'Moderate') return c.amber;
    if (level === 'Low') return c.green;
    return c.muted;
  };

  const SectionTitle = ({ children, right }) => (
    <View style={styles.sectionHeader}>
      <Text style={styles.sectionTitle}>{children}</Text>
      {right || null}
    </View>
  );

  const ActionButton = ({ title, onPress, secondary = false }) => (
    <TouchableOpacity
      activeOpacity={0.85}
      onPress={onPress}
      style={[styles.actionButton, secondary && styles.secondaryButton]}
    >
      <Text style={[styles.actionButtonText, secondary && styles.secondaryButtonText]}>
        {title}
      </Text>
    </TouchableOpacity>
  );
    const Detail = ({ title, value, color }) => (
    <View style={styles.detailRow}>
      <Text style={styles.detailLabel}>{title}</Text>
      <Text style={[styles.detailValue, color ? { color } : null]}>
        {value === undefined || value === null ? 'Not available' : String(value)}
      </Text>
    </View>
  );

  const renderPermissionResults = (view) => {
    const filtered = view.items.filter((item) => (
      item.name.toLowerCase().includes(search.toLowerCase())
      && (riskFilter === 'All' || item.level === riskFilter)
    ));

    return (
      <View>
        <SectionTitle right={
          <Text style={styles.mutedText}>{view.items.length} recognised</Text>
        }>
          Permission details
        </SectionTitle>

        {filtered.map((item) => {
          const isOpen = !!expanded[item.id];

          return (
            <View key={item.id} style={styles.permissionCard}>
              <TouchableOpacity
                activeOpacity={0.8}
                accessibilityRole="button"
                accessibilityState={{ expanded: isOpen }}
                onPress={() => setExpanded((old) => ({
                  ...old,
                  [item.id]: !old[item.id],
                }))}
              >
                <View style={styles.permissionTop}>
                  <View style={styles.permissionNameArea}>
                    <Text style={styles.permissionName} numberOfLines={2}>
                      {item.name}
                    </Text>
                    <Text style={styles.permissionHint}>
                      Tap to {isOpen ? 'hide' : 'view'} details
                    </Text>
                  </View>
                  <View style={[
                    styles.riskBadge,
                    { backgroundColor: `${riskColor(item.level)}22` },
                  ]}>
                    <Text style={[
                      styles.riskBadgeText,
                      { color: riskColor(item.level) },
                    ]}>
                      {item.level}
                    </Text>
                  </View>
                  <Text style={styles.chevron}>{isOpen ? '−' : '+'}</Text>
                </View>
              </TouchableOpacity>

              {isOpen && (
                <View style={styles.expandedDetails}>
                  <Detail title="What it allows" value={item.description} />
                  <Detail title="Why an app might ask" value={item.possibleUse} />
                  <Detail title="Why it matters" value={item.concern} />
                  <Detail title="Reason for this label" value={item.reason} />
                  <Detail title="What you can do" value={item.advice} />
                  {item.source ? (
                    <TouchableOpacity
                      accessibilityRole="link"
                      onPress={() => Linking.openURL(item.source)
                        .catch(() => setMessage('Unable to open the documentation link.'))}
                    >
                      <Text style={styles.linkText}>Android documentation ↗</Text>
                    </TouchableOpacity>
                  ) : null}
                </View>
              )}
            </View>
          );
        })}

        {filtered.length === 0 && (
          <Text style={styles.emptyText}>No matching permissions found.</Text>
        )}

        {view.unknown.length > 0 && (
          <View style={styles.infoCard}>
            <Text style={styles.infoTitle}>Unrecognised permissions</Text>
            {view.unknown.map((item) => (
              <Text key={item} style={styles.bodyText}>• {item}</Text>
            ))}
          </View>
        )}
      </View>
    );
  };

  const renderAnalysis = () => {
    if (!analysis) return null;

    const view = toViewModel(analysis);

    return (
      <View style={styles.resultsContainer}>
        <SectionTitle right={
          <TouchableOpacity onPress={resetAnalysis}>
            <Text style={styles.linkText}>New analysis</Text>
          </TouchableOpacity>
        }>
          Analysis overview
        </SectionTitle>

        <View style={styles.summaryGrid}>
          <View style={styles.summaryCard}>
            <Text style={styles.summaryNumber}>{view.items.length}</Text>
            <Text style={styles.summaryLabel}>Recognised</Text>
          </View>
          <View style={styles.summaryCard}>
            <Text style={styles.summaryNumber}>{view.unknown.length}</Text>
            <Text style={styles.summaryLabel}>Unknown</Text>
          </View>
          <View style={styles.summaryCard}>
            <Text style={[styles.summaryNumber, { color: c.red }]}>
              {view.highCount}
            </Text>
            <Text style={styles.summaryLabel}>High risk</Text>
          </View>
        </View>

        <Text style={styles.helperText}>
          Risk labels are assessments, not proof of harmful behaviour.
        </Text>

        <TextInput
          value={search}
          onChangeText={setSearch}
          placeholder="Search permissions..."
          placeholderTextColor={c.muted}
          style={styles.searchInput}
        />

        <View style={styles.filterRow}>
          {['All', 'High', 'Moderate', 'Low'].map((filter) => (
            <TouchableOpacity
              key={filter}
              onPress={() => setRiskFilter(filter)}
              style={[
                styles.filterChip,
                riskFilter === filter && styles.activeFilterChip,
              ]}
            >
              <Text style={[
                styles.filterText,
                riskFilter === filter && styles.activeFilterText,
              ]}>
                {filter}
              </Text>
            </TouchableOpacity>
          ))}
        </View>

        {renderPermissionResults(view)}

        {view.combinations.length > 0 && (
          <View style={styles.infoCard}>
            <Text style={styles.infoTitle}>Permission combinations</Text>
            {view.combinations.map((item) => (
              <View key={item.title}>
                <Text style={styles.featureTitle}>{item.title}</Text>
                <Text style={styles.bodyText}>{item.explanation}</Text>
                <Text style={styles.bodyText}>{item.privacy_impact}</Text>
              </View>
            ))}
          </View>
        )}

        {view.uncertainty ? (
          <View style={styles.infoCard}>
            <Text style={styles.infoTitle}>What this does not show</Text>
            <Text style={styles.bodyText}>{view.uncertainty}</Text>
          </View>
        ) : null}
      </View>
    );
  };

  const renderHome = () => (
    <View>
      <View style={styles.heroCard}>
        <Text style={styles.eyebrow}>UNDERSTAND · COMPARE · VERIFY</Text>
        <Text style={styles.heroTitle}>Your apps.</Text>
        <Text style={styles.heroTitle}>
          Your privacy.
          <Text style={{ color: c.green }}> Your choice.</Text>
        </Text>
        <Text style={styles.heroDescription}>
          Understand what app permissions mean and why they matter.
        </Text>
        <ActionButton
          title="Analyse permissions  →"
          onPress={() => setTab('Analyse')}
        />
        <Text style={styles.comingSoon}>
          Installed-app scanning is planned. For now, enter permission names.
        </Text>
      </View>

      <SectionTitle>Workspace</SectionTitle>
      <TouchableOpacity style={styles.featureCard} onPress={() => setTab('Analyse')}>
        <Text style={styles.featureIcon}>⌕</Text>
        <View style={styles.featureTextArea}>
          <Text style={styles.featureTitle}>Permission analysis</Text>
          <Text style={styles.featureDescription}>
            Enter permission names and see what they mean.
          </Text>
        </View>
        <Text style={styles.featureArrow}>›</Text>
      </TouchableOpacity>

      <TouchableOpacity
        style={styles.featureCard}
        onPress={() => setTab('Compare')}
      >
        <Text style={styles.featureIcon}>⇄</Text>
        <View style={styles.featureTextArea}>
          <Text style={styles.featureTitle}>Version comparison</Text>
          <Text style={styles.featureDescription}>
            Compare permission changes between app versions.
          </Text>
        </View>
        <Text style={styles.featureArrow}>›</Text>
      </TouchableOpacity>

      <View style={styles.tipCard}>
        <Text style={styles.tipLabel}>PRIVACY TIP</Text>
        <Text style={styles.tipText}>
          An app should only need permissions that make sense for its features.
        </Text>
           </View>
      <Text style={styles.developerCredit}>Built by DRS</Text>
    </View>
  );

  const renderScan = () => (
    <View>
      <SectionTitle>Permission analysis</SectionTitle>
      <Text style={styles.pageDescription}>
        Enter permission names to test the current analysis API.
      </Text>

      <View style={styles.infoCard}>
        <Text style={styles.infoTitle}>Developer testing mode</Text>
        <Text style={styles.bodyText}>
          This manual input is temporary. The planned phone scanner will list
          installed apps automatically.
        </Text>
      </View>

      <Text style={styles.inputLabel}>Permission names</Text>
      <TextInput
        value={permissions}
        onChangeText={setPermissions}
        placeholder="Example: CAMERA, RECORD_AUDIO"
        placeholderTextColor={c.muted}
        multiline
        style={[styles.searchInput, styles.permissionInput]}
      />

      {message !== '' && (
        <Text style={styles.errorText}>{message}</Text>
      )}

      <ActionButton
        title={loading ? 'Analysing...' : 'Analyse permissions'}
        onPress={runAnalysis}
      />

      {loading && (
        <View style={styles.loadingCard}>
          <ActivityIndicator size="large" color={c.cyan} />
          <Text style={styles.loadingTitle}>
            Checking your app's privacy...
          </Text>
          <Text style={styles.loadingTip}>{TIPS[tipIndex]}</Text>
        </View>
      )}

      {renderAnalysis()}
    </View>
  );

  const renderCompare = () => (
    <View>
      <SectionTitle>Version comparison</SectionTitle>
      <View style={styles.heroCard}>
        <Text style={styles.heroTitle}>See what changed.</Text>
        <Text style={styles.heroDescription}>
          Compare two app-version permission records and privacy-policy
          snapshots to understand what was added, removed, or changed.
        </Text>
        <View style={styles.comingSoonBadge}>
          <Text style={styles.comingSoon}>Coming in the next development phase</Text>
        </View>
      </View>
    </View>
  );
    const renderSettings = () => (
    <View>
      <SectionTitle>Settings</SectionTitle>

      <View style={styles.settingCard}>
        <View style={styles.settingTextArea}>
          <Text style={styles.featureTitle}>Dark appearance</Text>
          <Text style={styles.featureDescription}>
            Switch between dark and light themes.
          </Text>
        </View>
        <Switch
          value={darkMode}
          onValueChange={setDarkMode}
          trackColor={{ false: '#AAB6C5', true: c.green }}
          thumbColor="#FFFFFF"
        />
      </View>

      <View style={styles.infoCard}>
        <Text style={styles.infoTitle}>About PermissionWise</Text>
        <Text style={styles.bodyText}>
          An evidence-linked privacy assistant designed to help people
          understand app permissions.
        </Text>
        <Text style={styles.versionText}>PermissionWise · Development build</Text>
                <Text style={styles.developerCredit}>Built by DRS</Text>
      </View>
    </View>
  );

  const renderCurrentScreen = () => {
    if (tab === 'Home') return renderHome();
    if (tab === 'Analyse') return renderScan();
    if (tab === 'Compare') return renderCompare();
    return renderSettings();
  };

  const navItems = [
    { name: 'Home', icon: '⌂' },
    { name: 'Analyse', icon: '⌕' },
    { name: 'Compare', icon: '⇄' },
    { name: 'Settings', icon: '⚙' },
  ];

  return (
    <View style={styles.container}>
      <StatusBar style={darkMode ? 'light' : 'dark'} />

      <View style={[styles.header, { paddingTop: insets.top + 14 }]}>
        <View>
          <Text style={styles.brand}>
            Permission<Text style={{ color: c.green }}>Wise</Text>
          </Text>
          <Text style={styles.headerSubtitle}>YOUR PRIVACY, UNDERSTOOD</Text>
        </View>
        <View style={styles.headerStatus}>
          <View style={styles.statusDot} />
          <Text style={styles.statusText}>BETA</Text>
        </View>
      </View>

      <ScrollView
        style={styles.scroll}
        contentContainerStyle={styles.scrollContent}
        showsVerticalScrollIndicator={false}
        keyboardShouldPersistTaps="handled"
      >
        {renderCurrentScreen()}
      </ScrollView>

      <View style={[styles.bottomNav, { paddingBottom: insets.bottom + 8 }]}>
        {navItems.map((item) => {
          const active = tab === item.name;
          return (
            <TouchableOpacity
              key={item.name}
              style={styles.navItem}
              activeOpacity={0.8}
              onPress={() => setTab(item.name)}
            >
              <Text style={[
                styles.navIcon,
                active && styles.activeNavText,
              ]}>
                {item.icon}
              </Text>
              <Text style={[
                styles.navLabel,
                active && styles.activeNavText,
              ]}>
                {item.name}
              </Text>
              {active && <View style={styles.navIndicator} />}
            </TouchableOpacity>
          );
        })}
      </View>
    </View>
  );
}

function makeStyles(c) {
  return StyleSheet.create({
    container: {
      flex: 1,
      backgroundColor: c.background,
    },
    header: {
      paddingHorizontal: 22,
      paddingBottom: 18,
      flexDirection: 'row',
      alignItems: 'center',
      justifyContent: 'space-between',
      borderBottomWidth: 1,
      borderBottomColor: c.border,
    },
    brand: {
      fontSize: 25,
      fontWeight: '800',
      color: c.text,
      letterSpacing: -0.8,
    },
    headerSubtitle: {
      fontSize: 9,
      color: c.muted,
      letterSpacing: 2,
      marginTop: 3,
      fontWeight: '700',
    },
    headerStatus: {
      flexDirection: 'row',
      alignItems: 'center',
      paddingHorizontal: 11,
      paddingVertical: 7,
      borderRadius: 20,
      backgroundColor: c.surface2,
    },
    statusDot: {
      height: 7,
      width: 7,
      borderRadius: 5,
      backgroundColor: c.green,
      marginRight: 6,
    },
    statusText: {
      fontSize: 10,
      fontWeight: '800',
      color: c.green,
      letterSpacing: 1,
    },
    scroll: {
      flex: 1,
    },
    scrollContent: {
      padding: 20,
      paddingBottom: 35,
    },
    heroCard: {
      backgroundColor: c.surface,
      borderWidth: 1,
      borderColor: c.border,
      borderRadius: 23,
      padding: 22,
      marginBottom: 27,
    },
    eyebrow: {
      color: c.cyan,
      fontSize: 10,
      letterSpacing: 1.7,
      fontWeight: '800',
      marginBottom: 18,
    },
    heroTitle: {
      color: c.text,
      fontSize: 28,
      fontWeight: '800',
      letterSpacing: -0.8,
      lineHeight: 35,
    },
    heroDescription: {
      color: c.muted,
      fontSize: 14,
      lineHeight: 22,
      marginTop: 12,
      marginBottom: 20,
    },
    actionButton: {
      backgroundColor: c.cyan,
      paddingVertical: 15,
      paddingHorizontal: 18,
      alignItems: 'center',
      justifyContent: 'center',
      borderRadius: 13,
      marginTop: 8,
    },
    actionButtonText: {
      color: '#061321',
      fontSize: 14,
      fontWeight: '800',
    },
    secondaryButton: {
      backgroundColor: c.surface2,
      borderWidth: 1,
      borderColor: c.border,
    },
    secondaryButtonText: {
      color: c.text,
    },
    comingSoon: {
      color: c.muted,
      fontSize: 11,
      lineHeight: 17,
      marginTop: 12,
    },
    comingSoonBadge: {
      backgroundColor: c.surface2,
      borderRadius: 12,
      padding: 12,
      marginTop: 6,
    },
    sectionHeader: {
      flexDirection: 'row',
      alignItems: 'center',
      justifyContent: 'space-between',
      marginBottom: 13,
      marginTop: 5,
    },
    sectionTitle: {
      fontSize: 18,
      fontWeight: '800',
      color: c.text,
    },
    mutedText: {
      fontSize: 11,
      color: c.muted,
    },
    featureCard: {
      backgroundColor: c.surface,
      borderWidth: 1,
      borderColor: c.border,
      borderRadius: 16,
      padding: 16,
      flexDirection: 'row',
      alignItems: 'center',
      marginBottom: 11,
    },
    featureIcon: {
      fontSize: 27,
      color: c.cyan,
      width: 42,
      textAlign: 'center',
    },
    featureTextArea: {
      flex: 1,
      marginLeft: 10,
    },
    featureTitle: {
      fontSize: 14,
      color: c.text,
      fontWeight: '800',
    },
    featureDescription: {
      color: c.muted,
      fontSize: 12,
      lineHeight: 18,
      marginTop: 4,
    },
    featureArrow: {
      fontSize: 25,
      color: c.muted,
      marginLeft: 8,
    },
    tipCard: {
      backgroundColor: c.surface2,
      borderRadius: 16,
      padding: 17,
      marginTop: 12,
    },
    tipLabel: {
      color: c.green,
      fontSize: 10,
      fontWeight: '800',
      letterSpacing: 1.5,
      marginBottom: 8,
    },
    tipText: {
      color: c.text,
      fontSize: 13,
      lineHeight: 20,
    },
    pageDescription: {
      color: c.muted,
      fontSize: 13,
      lineHeight: 20,
      marginBottom: 15,
    },
    infoCard: {
      backgroundColor: c.surface,
      borderWidth: 1,
      borderColor: c.border,
      borderRadius: 15,
      padding: 16,
      marginBottom: 15,
    },
    infoTitle: {
      color: c.text,
      fontSize: 14,
      fontWeight: '800',
      marginBottom: 8,
    },
    bodyText: {
      color: c.muted,
      fontSize: 12,
      lineHeight: 19,
      marginTop: 4,
    },
    inputLabel: {
      color: c.text,
      fontWeight: '700',
      fontSize: 13,
      marginBottom: 9,
      marginTop: 5,
    },
    searchInput: {
      backgroundColor: c.surface,
      borderWidth: 1,
      borderColor: c.border,
      borderRadius: 13,
      paddingHorizontal: 14,
      paddingVertical: 13,
      color: c.text,
      fontSize: 13,
      marginBottom: 13,
    },
    permissionInput: {
      minHeight: 95,
      textAlignVertical: 'top',
    },
    errorText: {
      color: c.red,
      fontSize: 12,
      marginBottom: 10,
      lineHeight: 18,
    },
    loadingCard: {
      backgroundColor: c.surface,
      borderRadius: 16,
      borderWidth: 1,
      borderColor: c.border,
      padding: 22,
      alignItems: 'center',
      marginTop: 18,
    },
    loadingTitle: {
      color: c.text,
      fontWeight: '800',
      fontSize: 14,
      marginTop: 14,
    },
    loadingTip: {
      color: c.muted,
      fontSize: 12,
      lineHeight: 19,
      textAlign: 'center',
      marginTop: 9,
    },
    resultsContainer: {
      marginTop: 25,
    },
    summaryGrid: {
      flexDirection: 'row',
      gap: 9,
      marginBottom: 10,
    },
    summaryCard: {
      flex: 1,
      backgroundColor: c.surface,
      borderWidth: 1,
      borderColor: c.border,
      borderRadius: 14,
      paddingVertical: 15,
      paddingHorizontal: 7,
      alignItems: 'center',
    },
    summaryNumber: {
      color: c.cyan,
      fontSize: 24,
      fontWeight: '800',
    },
    summaryLabel: {
      color: c.muted,
      fontSize: 10,
      marginTop: 5,
      textAlign: 'center',
    },
    helperText: {
      color: c.muted,
      fontSize: 11,
      lineHeight: 17,
      marginBottom: 15,
    },
    filterRow: {
      flexDirection: 'row',
      gap: 8,
      marginBottom: 17,
    },
    filterChip: {
      borderRadius: 18,
      borderWidth: 1,
      borderColor: c.border,
      paddingVertical: 7,
      paddingHorizontal: 13,
      backgroundColor: c.surface,
    },
    activeFilterChip: {
      backgroundColor: c.cyan,
      borderColor: c.cyan,
    },
    filterText: {
      color: c.muted,
      fontSize: 11,
      fontWeight: '700',
    },
    activeFilterText: {
      color: '#061321',
    },
    permissionCard: {
      backgroundColor: c.surface,
      borderWidth: 1,
      borderColor: c.border,
      borderRadius: 14,
      padding: 14,
      marginBottom: 9,
    },
    permissionTop: {
      flexDirection: 'row',
      alignItems: 'center',
    },
    permissionNameArea: {
      flex: 1,
      paddingRight: 8,
    },
    permissionName: {
      color: c.text,
      fontSize: 12,
      fontWeight: '700',
      lineHeight: 18,
    },
    permissionHint: {
      color: c.muted,
      fontSize: 10,
      marginTop: 4,
    },
    riskBadge: {
      paddingHorizontal: 9,
      paddingVertical: 5,
      borderRadius: 9,
    },
    riskBadgeText: {
      fontSize: 10,
      fontWeight: '800',
    },
    chevron: {
      color: c.cyan,
      fontSize: 21,
      marginLeft: 10,
      width: 15,
      textAlign: 'center',
    },
    expandedDetails: {
      borderTopWidth: 1,
      borderTopColor: c.border,
      marginTop: 13,
      paddingTop: 11,
    },
    detailRow: {
      marginBottom: 10,
    },
    detailLabel: {
      color: c.cyan,
      fontSize: 10,
      fontWeight: '800',
      marginBottom: 4,
    },
    detailValue: {
      color: c.muted,
      fontSize: 12,
      lineHeight: 18,
    },
    emptyText: {
      color: c.muted,
      fontSize: 12,
      paddingVertical: 15,
      textAlign: 'center',
    },
    linkText: {
      color: c.cyan,
      fontWeight: '700',
      fontSize: 12,
    },
    settingCard: {
      backgroundColor: c.surface,
      borderWidth: 1,
      borderColor: c.border,
      borderRadius: 15,
      padding: 16,
      flexDirection: 'row',
      alignItems: 'center',
      marginBottom: 15,
    },
    settingTextArea: {
      flex: 1,
      marginRight: 12,
    },
    versionText: {
      color: c.muted,
      fontSize: 10,
      marginTop: 13,
    },
    bottomNav: {
      flexDirection: 'row',
      backgroundColor: c.surface,
      borderTopWidth: 1,
      borderTopColor: c.border,
      paddingTop: 9,
      paddingHorizontal: 5,
    },
    navItem: {
      flex: 1,
      alignItems: 'center',
      justifyContent: 'center',
      paddingVertical: 4,
    },
    navIcon: {
      color: c.muted,
      fontSize: 21,
      marginBottom: 3,
    },
    navLabel: {
      color: c.muted,
      fontSize: 10,
      fontWeight: '600',
    },
    activeNavText: {
      color: c.cyan,
      fontWeight: '800',
    },
    navIndicator: {
      width: 17,
      height: 3,
      borderRadius: 3,
      backgroundColor: c.cyan,
      marginTop: 5,
    },
        developerCredit: {
      color: c.muted,
      fontSize: 10,
      textAlign: 'center',
      letterSpacing: 1,
      marginTop: 18,
      marginBottom: 8,
    },
  });
}