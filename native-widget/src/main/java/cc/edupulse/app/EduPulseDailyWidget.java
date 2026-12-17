package cc.edupulse.app;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.graphics.Color;
import android.widget.RemoteViews;
import java.text.SimpleDateFormat;
import java.util.Locale;
import java.util.Date;

public class EduPulseDailyWidget extends AppWidgetProvider {
  private static final String PREFS = "edupulse_daily_widget";
  private static final String ACTION = "cc.edupulse.app.WIDGET_ACTION";
  private static final String EXTRA = "widget_action";

  @Override public void onReceive(Context context, Intent intent) {
    super.onReceive(context, intent);
    if (ACTION.equals(intent.getAction())) {
      String action = intent.getStringExtra(EXTRA);
      SharedPreferences p = todayPrefs(context);
      if (action != null) {
        if (action.matches("LECTURE_[1-6]")) {
          int n = action.charAt(8) - '0';
          p.edit().putBoolean("lecture_" + n, !p.getBoolean("lecture_" + n, false)).apply();
        } else if ("MCQ_50".equals(action) || "MCQ_100".equals(action)) {
          int add = "MCQ_50".equals(action) ? 50 : 100;
          p.edit().putInt("mcqs", Math.min(500, p.getInt("mcqs", 0) + add)).apply();
        } else if ("REVISION".equals(action)) {
          p.edit().putBoolean("revision", !p.getBoolean("revision", false)).apply();
        } else if ("NCERT".equals(action)) {
          p.edit().putBoolean("ncert", !p.getBoolean("ncert", false)).apply();
        } else if ("TEST".equals(action)) {
          p.edit().putBoolean("test", !p.getBoolean("test", false)).apply();
        } else if ("RESET".equals(action)) {
          p.edit().clear().putString("date", localDate()).apply();
        }
      }
      AppWidgetManager manager = AppWidgetManager.getInstance(context);
      int[] ids = manager.getAppWidgetIds(new ComponentName(context, EduPulseDailyWidget.class));
      for (int id : ids) update(context, manager, id);
      EduPulseQuestionsWidget.refresh(context);
    }
  }

  private static PendingIntent actionIntent(Context c, int id, String action) {
    Intent i = new Intent(c, EduPulseDailyWidget.class);
    i.setAction(ACTION);
    i.putExtra(EXTRA, action);
    i.setData(android.net.Uri.parse("edupulse-widget://" + id + "/" + action));
    return PendingIntent.getBroadcast(c, id * 100 + action.hashCode(), i,
      PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
  }

  private static void bind(RemoteViews v, Context c, int id, int view, String action) {
    v.setOnClickPendingIntent(view, actionIntent(c, id, action));
  }

  private static String localDate() {
    return new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(new Date());
  }

  static SharedPreferences todayPrefs(Context c) {
    SharedPreferences p = c.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
    String today = localDate();
    if (!today.equals(p.getString("date", ""))) {
      p.edit().clear().putString("date", today).commit();
    }
    return p;
  }

  static void refresh(Context c) {
    AppWidgetManager manager = AppWidgetManager.getInstance(c);
    int[] ids = manager.getAppWidgetIds(new ComponentName(c, EduPulseDailyWidget.class));
    for (int id : ids) update(c, manager, id);
  }

  static void update(Context c, AppWidgetManager manager, int id) {
    SharedPreferences p = todayPrefs(c);
    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.edupulse_daily_widget);
    int lectures = 0;
    for (int n = 1; n <= 6; n++) {
      boolean done = p.getBoolean("lecture_" + n, false);
      if (done) lectures++;
      int view = c.getResources().getIdentifier("lecture_" + n, "id", c.getPackageName());
      v.setTextViewText(view, done ? "✓ " + n : String.valueOf(n));
      v.setTextColor(view, Color.parseColor(done ? "#101725" : "#BFC9D8"));
      v.setInt(view, "setBackgroundResource", done ? R.drawable.widget_chip_done : R.drawable.widget_chip);
      bind(v, c, id, view, "LECTURE_" + n);
    }
    int mcqs = p.getInt("mcqs", 0);
    boolean revision = p.getBoolean("revision", false);
    boolean ncert = p.getBoolean("ncert", false);
    boolean test = p.getBoolean("test", false);
    int completed = (lectures == 6 ? 1 : 0) + (mcqs >= 500 ? 1 : 0) + (revision ? 1 : 0) + (ncert ? 1 : 0) + (test ? 1 : 0);
    v.setTextViewText(R.id.widget_total, completed + "/5");
    v.setTextViewText(R.id.widget_lecture_count, lectures + "/6");
    v.setTextViewText(R.id.widget_mcq_count, mcqs + "/500");
    v.setTextViewText(R.id.widget_mcq_input, String.valueOf(mcqs));
    v.setProgressBar(R.id.widget_mcq_bar, 500, mcqs, false);
    v.setTextViewText(R.id.widget_revision, revision ? "✓  Revision completed" : "○  Revision");
    v.setTextViewText(R.id.widget_ncert_done, ncert ? "✓  NCERT" : "○  NCERT");
    v.setTextViewText(R.id.widget_test_done, test ? "✓  Test" : "○  Test");
    v.setTextColor(R.id.widget_revision, Color.parseColor(revision ? "#B6F269" : "#FFFFFF"));
    v.setTextColor(R.id.widget_ncert_done, Color.parseColor(ncert ? "#B6F269" : "#FFFFFF"));
    v.setTextColor(R.id.widget_test_done, Color.parseColor(test ? "#B6F269" : "#FFFFFF"));
    bind(v, c, id, R.id.widget_reset, "RESET");
    bind(v, c, id, R.id.widget_revision, "REVISION");
    bind(v, c, id, R.id.widget_ncert_done, "NCERT");
    bind(v, c, id, R.id.widget_test_done, "TEST");
    bind(v, c, id, R.id.widget_plus50, "MCQ_50");
    bind(v, c, id, R.id.widget_plus100, "MCQ_100");
    v.setTextViewText(R.id.widget_date, new SimpleDateFormat("EEE, d MMM", Locale.ENGLISH).format(new Date()).toUpperCase(Locale.ENGLISH));
    v.setProgressBar(R.id.widget_total_bar, 5, completed, false);
    manager.updateAppWidget(id, v);
  }

  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
    for (int id : ids) update(c, m, id);
  }
}
